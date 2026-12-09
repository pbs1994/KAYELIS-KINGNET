#!/usr/bin/env python3
"""Génère les 6 pages HTML statiques du site Kayeli's King Net.

Usage : python3 tools/build.py   (depuis la racine du dépôt)
Les pages générées sont du HTML pur : le site n'a besoin d'aucun build pour être servi.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEL1, TEL1H = "+33752502490", "07 52 50 24 90"
TEL2, TEL2H = "+33746368935", "07 46 36 89 35"
EMAIL = "kayelisknet@gmail.com"
# Clé publique Web3Forms (envoi des formulaires par e-mail, offre gratuite 250 envois/mois)
W3F_KEY = "b40d099d-faf8-4975-8664-4525f90e062d"
P = "assets/img/photos/"

# Identité légale — avis de situation au répertoire SIRENE (Insee) du 02/12/2026
LEGAL = {
    "exploitant": "Jeannine Françoise Régine Thomaseau",
    "forme": "Entrepreneur individuel (EI)",
    "nom_commercial": "KAYELIS' KINGNET",
    "adresse": "40 rue Alexandre Dumas, 75011 Paris",
    "siren": "132 836 826",
    "siret": "132 836 826 00017",
    "ape": "81.22Z — Autres activités de nettoyage des bâtiments et nettoyage industriel",
    "debut": "9 novembre 2026",
}
# Hébergeur du site : À COMPLÉTER à la mise en ligne (nom, adresse, téléphone ou site web)
HEBERGEUR = "OVH SAS — 2 rue Kellermann, 59100 Roubaix, France — <a href=\"https://www.ovhcloud.com\" target=\"_blank\" rel=\"noopener\">www.ovhcloud.com</a>"
SITE = "https://kayelis-kingnet.com"
LEGAL_DATE = "9 décembre 2026"


def ic(paths, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


I = {
    "home": ic('<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>'),
    "factory": ic('<path d="M3 21V10l5 3V10l5 3V10l5 3V4h3v17z"/><path d="M7 17h2M11 17h2M15 17h2"/>'),
    "window": ic('<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M12 3v18M4 12h16"/><path d="m15 6 3 3M14.5 8.5l1.5 1.5"/>'),
    "office": ic('<path d="M4 21V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v16"/><path d="M15 9h3a2 2 0 0 1 2 2v10"/><path d="M8 7h3M8 11h3M8 15h3M3 21h18"/>'),
    "spray": ic('<path d="M9 9h5v2.5a2 2 0 0 1 1 1.7V21H8v-7.8a2 2 0 0 1 1-1.7z"/><path d="M10 9V6h4l3 2"/><path d="M10 6V4h3"/><path d="M19 4h.01M21 6h.01M21 2h.01"/>'),
    "building": ic('<rect x="3" y="7" width="8" height="14" rx="1"/><rect x="11" y="3" width="10" height="18" rx="1"/><path d="M6 11h2M6 15h2M14 7h2M18 7h.01M14 11h2M18 11h.01M14 15h2M18 15h.01"/>'),
    "handshake": ic('<path d="m11 17 2 2a1.4 1.4 0 0 0 2-2"/><path d="m14 14 2.5 2.5a1.4 1.4 0 0 0 2-2l-3.9-3.9a2.8 2.8 0 0 0-4 0l-.9.9a1.4 1.4 0 0 1-2-2l2.8-2.8a4 4 0 0 1 4.9-.6l.5.3a2 2 0 0 0 1.4.3L21 6"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1.4 1.4 0 0 0 2-2"/><path d="M3 4h8"/>'),
    "shield": ic('<path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.4 7.5 9.5 4.4-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>'),
    "clock": ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
    "thumb": ic('<path d="M7 10v11H3V10z"/><path d="M7 10l4-7a2.5 2.5 0 0 1 2.5 3L13 10h6a2 2 0 0 1 2 2.3l-1.2 7A2 2 0 0 1 17.8 21H7"/>'),
    "phone": ic('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'),
    "mail": ic('<rect x="2.5" y="4.5" width="19" height="15" rx="2"/><path d="m3 6 9 7 9-7"/>'),
    "arrow": ic('<path d="M5 12h14M13 6l6 6-6 6"/>', "arrow"),
    "doc": ic('<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>'),
    "sparkle": ic('<path d="M12 3c.5 4 1.9 5.5 6 6-4.1.5-5.5 2-6 6-.5-4-1.9-5.5-6-6 4.1-.5 5.5-2 6-6z"/><path d="M19 15c.2 1.5.8 2.1 2.2 2.3-1.4.2-2 .8-2.2 2.2-.2-1.4-.8-2-2.2-2.2 1.4-.2 2-.8 2.2-2.3z"/>'),
    "calendar": ic('<rect x="3" y="4.5" width="18" height="16.5" rx="2"/><path d="M16 3v3M8 3v3M3 10h18"/><path d="m9 15 2 2 4-4"/>'),
    "user": ic('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
    "briefcase": ic('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>'),
    "copy": ic('<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>'),
    "crown": ic('<path d="M3 18 2 7l5.5 4.5L12 4l4.5 7.5L22 7l-1 11z"/><path d="M3 21h18"/>'),
}

LOGO = '''<svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true">
  <defs><linearGradient id="lg-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbe3a0"/><stop offset=".45" stop-color="#d4a24c"/><stop offset=".7" stop-color="#a8752f"/><stop offset="1" stop-color="#f2cf7e"/></linearGradient></defs>
  <circle cx="32" cy="32" r="30" fill="#0b1d5c" stroke="url(#lg-gold)" stroke-width="2"/>
  <path d="M15 42 12.5 22l10 8.5L32 15l9.5 15.5 10-8.5L49 42z" fill="url(#lg-gold)"/>
  <rect x="15" y="44.5" width="34" height="4.5" rx="1.5" fill="url(#lg-gold)"/>
  <circle cx="12.5" cy="21" r="2.6" fill="#f2cf7e"/><circle cx="32" cy="13.5" r="2.8" fill="#f2cf7e"/><circle cx="51.5" cy="21" r="2.6" fill="#f2cf7e"/>
  <path d="M32 27.5l2.8 4.5-2.8 4.5-2.8-4.5z" fill="#0b1d5c"/>
</svg>'''

CROWN_SEAL = LOGO.replace('class="brand-mark"', 'class="seal-mark"').replace('lg-gold', 'lg-gold3')
CROWN_SPIN = LOGO.replace('class="brand-mark"', 'class="spin-mark"').replace('lg-gold', 'lg-gold4')
CROWN_BIG = LOGO.replace('class="brand-mark"', 'class="crown-big"').replace('lg-gold', 'lg-gold2')

# key, icon, title, audience, short, long, bullets, image
SERVICES = [
    ("menage", "home", "Ménage à domicile et en entreprise", "Particuliers & professionnels",
     "Un intérieur ou un espace de travail entretenu avec soin, à la fréquence qui vous convient.",
     "Nous prenons en charge l'entretien de votre logement ou de vos locaux : dépoussiérage, sols, cuisine, sanitaires, espaces communs. Vous retrouvez un lieu propre et sain, sans y consacrer votre temps.",
     ["Dépoussiérage des surfaces et du mobilier", "Aspiration et lavage des sols", "Cuisine et sanitaires désinfectés", "Intervention ponctuelle ou régulière"], "menage"),
    ("industriel", "factory", "Nettoyage industriel", "Entrepôts, ateliers, sites de production",
     "Des sites industriels et techniques remis au propre, dans le respect de vos contraintes d'activité.",
     "Ateliers, entrepôts, zones de stockage ou de production : nous adaptons nos méthodes et notre matériel à la nature de vos surfaces et au rythme de votre activité, pour un environnement de travail propre et plus sûr.",
     ["Sols industriels et zones de circulation", "Dégraissage et nettoyage en profondeur", "Locaux sociaux, vestiaires, sanitaires", "Planning calé sur vos horaires d'activité"], "industriel"),
    ("vitres", "window", "Nettoyage de vitres", "Logements, bureaux, vitrines",
     "Des vitres éclatantes, sans traces, pour laisser entrer toute la lumière.",
     "Fenêtres, baies vitrées, vitrines de commerce ou façades vitrées de bureaux : nous nettoyons vitres, cadres et rebords pour un résultat net, sans auréoles ni traces.",
     ["Vitres intérieures et extérieures", "Baies vitrées et vitrines", "Cadres, rebords et encadrements", "Particuliers et professionnels"], "vitres"),
    ("bureaux", "office", "Bureaux & locaux professionnels", "Entreprises, cabinets, commerces",
     "Un cadre de travail impeccable pour vos équipes et une image soignée pour vos visiteurs.",
     "Bureaux, open spaces, salles de réunion, accueil, commerces : nous assurons l'entretien de vos locaux professionnels, en dehors de vos heures d'ouverture si nécessaire, pour que vos équipes travaillent dans un espace propre.",
     ["Postes de travail et salles de réunion", "Accueil, couloirs et espaces communs", "Cuisines, espaces de pause, sanitaires", "Vidage des corbeilles et tri"], "bureaux"),
    ("travaux", "spray", "Remise en état après travaux", "Fin de chantier, rénovation",
     "Après les travaux, nous effaçons poussière, traces de plâtre et de peinture pour un lieu prêt à vivre.",
     "Une rénovation ou une construction laisse toujours derrière elle poussières fines, résidus et salissures tenaces. Nous remettons les lieux en état pour une livraison, un emménagement ou une réouverture dans les meilleures conditions.",
     ["Évacuation des poussières de chantier", "Traces de peinture, plâtre et colle", "Sols, plinthes, menuiseries et vitres", "Lieux prêts pour la livraison ou l'emménagement"], "travaux"),
    ("logements", "building", "Appartements & maisons", "Entretien, emménagement, fin de bail",
     "Votre appartement ou votre maison nettoyé de fond en comble, pour un emménagement ou un état des lieux serein.",
     "Avant une entrée dans les lieux, après un déménagement ou pour un grand nettoyage, nous prenons en charge l'ensemble du logement, pièce par pièce, jusque dans les moindres recoins.",
     ["Grand nettoyage pièce par pièce", "Préparation d'état des lieux", "Électroménager, placards, rangements", "Appartements, maisons et studios"], "logements"),
]

PROMISES = [
    ("handshake", "Travail soigné", "Le souci du détail à chaque passage, jusque dans les recoins."),
    ("shield", "Sérieux & professionnalisme", "Des intervenants fiables, ponctuels et discrets."),
    ("clock", "Intervention rapide", "Une réponse sans attendre et un créneau au plus près de vos besoins."),
    ("thumb", "Devis gratuit", "Une proposition claire, adaptée à votre lieu, sans engagement."),
]

NAV = [("index.html", "Accueil"), ("services.html", "Services"), ("professionnels.html", "Professionnels"),
       ("a-propos.html", "À propos"), ("contact.html", "Contact")]


def _size(name, w, h):
    """Dimensions réelles de l'image (évite les décalages de mise en page)."""
    try:
        from PIL import Image
        with Image.open(os.path.join(ROOT, P, name + ".webp")) as im:
            return im.size
    except Exception:
        return w, h


def img(name, alt, w=1400, h=934, cls="", eager=False, extra=""):
    w, h = _size(name, w, h)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{P}{name}.webp" width="{w}" height="{h}" alt="{alt}" {load}{extra}>'


def head(title, desc, page):
    ld = ""
    if page == "index.html":
        data = {
            "@context": "https://schema.org", "@type": "HousekeepingService",
            "name": "Kayeli's King Net", "slogan": "Propreté • Confiance • Excellence",
            "description": "Entreprise de nettoyage : ménage à domicile et en entreprise, nettoyage industriel, vitres, bureaux et locaux professionnels, remise en état après travaux, appartements et maisons.",
            "telephone": [TEL1H, TEL2H], "email": EMAIL, "url": SITE + "/",
            "address": {"@type": "PostalAddress", "streetAddress": "40 rue Alexandre Dumas", "postalCode": "75011", "addressLocality": "Paris", "addressCountry": "FR"},
        }
        ld = f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n'
    nav_links = "".join(
        f'<a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a>' for h, t in NAV)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#040b26">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Kayeli's King Net">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/{"" if page == "index.html" else page}">
<link rel="canonical" href="{SITE}/{"" if page == "index.html" else page}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script>document.documentElement.classList.add('js')</script>
{ld}</head>
<body class="page-{page[:-5]}">
<div class="doors" aria-hidden="true">
  <div class="leaf leaf-l"><span class="panel"></span><span class="panel"></span><span class="knob"></span></div>
  <div class="leaf leaf-r"><span class="panel"></span><span class="panel"></span><span class="knob"></span></div>
  <div class="door-seal">{CROWN_SEAL}</div>
</div>
<a class="skip-link" href="#contenu">Aller au contenu</a>
<div class="progress" aria-hidden="true"><span></span></div>
<header class="site-header">
  <div class="container">
    <a class="brand" href="index.html" aria-label="Kayeli's King Net — accueil">
      {LOGO}
      <span class="brand-name"><span class="b1 gold-text">Kayeli’s</span><span class="b2">KING NET</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-controls="nav" aria-expanded="false" aria-label="Ouvrir le menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Navigation principale">
      {nav_links}
      <a class="btn btn-gold btn-sm magnetic" href="devis.html">Devis gratuit {I["arrow"]}</a>
      <div class="nav-phone"><a href="tel:{TEL1}">{TEL1H}</a><a href="tel:{TEL2}">{TEL2H}</a></div>
    </nav>
  </div>
</header>
<main id="contenu">
'''


def foot(page=''):
    CROWN_JS = '\n<script type="module" src="assets/js/crown.js" async></script>' if page == 'index' else ''
    svc = "".join(f'<li><a href="services.html#{s[0]}">{s[2]}</a></li>' for s in SERVICES)
    pages = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f'''
</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div>
        <a class="brand" href="index.html" aria-label="Kayeli's King Net — accueil">
          {LOGO}
          <span class="brand-name"><span class="b1 gold-text">Kayeli’s</span><span class="b2">KING NET</span></span>
        </a>
        <p class="footer-tag">Votre partenaire propreté en toute confiance&nbsp;!</p>
        <p>Ménage, nettoyage professionnel et industriel, vitres et remise en état après travaux, pour les particuliers comme pour les entreprises.</p>
      </div>
      <div><h4>Services</h4><ul>{svc}</ul></div>
      <div><h4>Navigation</h4><ul>{pages}<li><a href="devis.html">Devis gratuit</a></li></ul></div>
      <div>
        <h4>Contact</h4>
        <ul class="footer-contact">
          <li>{I["phone"]}<a href="tel:{TEL1}">{TEL1H}</a></li>
          <li>{I["phone"]}<a href="tel:{TEL2}">{TEL2H}</a></li>
          <li>{I["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
        <p style="margin-top:1.6rem"><a class="btn btn-gold btn-sm" href="devis.html">Demander un devis {I["arrow"]}</a></p>
      </div>
    </div>
    <div class="footer-word" aria-hidden="true">Kayeli’s King Net</div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Kayeli’s King Net. Tous droits réservés. · <a href="mentions-legales.html">Mentions légales</a> · <a href="confidentialite.html">Politique de confidentialité</a></span>
      <span style="font-family:var(--serif);font-style:italic;color:var(--gold-300)">Propreté • Confiance • Excellence</span>
    </div>
  </div>
</footer>
<button class="fab-call" type="button" data-call aria-controls="call-sheet" aria-expanded="false" aria-label="Appeler Kayeli’s King Net">{I["phone"]}</button>
<div class="call-sheet" id="call-sheet" hidden>
  <p>Appelez-nous</p>
  <a href="tel:{TEL1}">{I["phone"]} {TEL1H}</a>
  <a href="tel:{TEL2}">{I["phone"]} {TEL2H}</a>
</div>
<button class="to-top" type="button" aria-label="Revenir en haut de la page">{I["arrow"]}</button>
<nav class="mobile-cta" aria-label="Contact rapide">
  <button type="button" data-call aria-controls="call-sheet" aria-expanded="false">{I["phone"]} Appeler</button>
  <a href="devis.html">{I["doc"]} Devis gratuit</a>
</nav>
<script src="assets/js/main.js" defer></script>{CROWN_JS}
</body>
</html>
'''


def page_hero(crumb, eyebrow, h1, lead, image, alt, extra="", tall=False):
    return f'''
<section class="page-hero on-dark{' tall' if tall else ''}">
  <div class="bg" data-parallax="0.12">{img(image, alt, 2000, 1333, eager=True)}</div>
  <div class="container">
    <p class="crumbs fade-up"><a href="index.html">Accueil</a> <span aria-hidden="true">/</span> {crumb}</p>
    <p class="eyebrow fade-up d1">{I["crown"]} {eyebrow}</p>
    <h1 class="fade-up d2">{h1}</h1>
    <p class="lead fade-up d3">{lead}</p>
    {extra}
  </div>
</section>'''


def cta(title="Un espace propre, c’est un <span class='gold-text i'>esprit serein.</span>",
        text="Parlez-nous de votre besoin : nous vous répondons rapidement avec un devis gratuit et sans engagement.",
        image="facade"):
    return f'''
<section class="cta grain">
  <div class="bg" data-parallax="0.18">{img(image, "", 2000, 1333)}</div>
  <div class="container">
    <div class="reveal">{CROWN_BIG}</div>
    <h2 class="reveal">{title}</h2>
    <p class="reveal" style="--d:.1s">{text}</p>
    <div class="actions reveal" style="--d:.2s">
      <a class="btn btn-gold magnetic" href="devis.html">{I["doc"]} Demander mon devis gratuit</a>
      <a class="btn btn-ghost" href="contact.html">Nous contacter {I["arrow"]}</a>
    </div>
    <div class="phones reveal" style="--d:.3s">
      <a href="tel:{TEL1}">{I["phone"]} {TEL1H}</a>
      <a href="tel:{TEL2}">{I["phone"]} {TEL2H}</a>
    </div>
  </div>
</section>'''


def features(numbered=True):
    out = []
    for n, (i, t, d) in enumerate(PROMISES):
        num = f'<span class="num">0{n + 1}</span>' if numbered else ""
        gold = " gold" if n == 3 else ""
        out.append(f'<div class="feature reveal" style="--d:{n * 0.08:.2f}s">{num}<div class="badge-ico{gold}">{I[i]}</div><h3>{t}</h3><p>{d}</p></div>')
    return '<div class="features">' + "".join(out) + "</div>"


def marquee():
    words = [s[2] for s in SERVICES] + ["Devis gratuit", "Intervention rapide"]
    chunk = "".join(f'<span>{w} {I["crown"]}</span>' for w in words)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{chunk}{chunk}</div></div>'


# ======================= Prise de rendez-vous (Cal.com) =======================
CAL_LINK = "kayelis-kingnet/20min"
# Valeurs exactes des réponses de la question « service » dans Cal.com (avec leur code couleur)
CAL_SERVICES = [
    ("menage", "🟦 Ménage à domicile et en entreprise", "#2f6fe4"),
    ("industriel", "🟫 Nettoyage industriel", "#8b5a2b"),
    ("vitres", "🟨 Nettoyage de vitres", "#f2c21b"),
    ("bureaux", "🟪 Bureaux & locaux professionnels", "#8e44ad"),
    ("travaux", "🟧 Remise en état après travaux", "#f08a1c"),
    ("logements", "🟩 Appartements & maisons", "#2e9e5b"),
]


def booking(title="Réservez votre <span class='gold-text i'>créneau</span>",
            lead="Choisissez un créneau de 20 minutes et le type d’intervention : nous vous rappelons à l’heure convenue pour faire le point sur votre besoin."):
    legend = "".join(
        f'<li><span class="dot" style="--c:{c}"></span>{v.split(" ", 1)[1]}</li>' for _, v, c in CAL_SERVICES)
    values = json.dumps({k: v for k, v, _ in CAL_SERVICES}, ensure_ascii=False).replace("'", "&#39;")
    return f'''
<section class="section bg-navy on-dark grain booking" id="rendez-vous">
  <div class="container">
    <div class="head center">
      <p class="eyebrow reveal">{I["calendar"]} Prendre rendez-vous</p>
      <h2 class="reveal">{title}</h2>
      <p class="reveal" style="--d:.1s">{lead}</p>
    </div>
    <ul class="cal-legend reveal" aria-label="Code couleur des interventions">{legend}</ul>
    <div class="cal-card">
      <div class="cal-embed" id="cal-inline" data-cal="{CAL_LINK}" data-cal-services='{values}'>
        <div class="cal-loading"><span class="spinner" aria-hidden="true"></span>Chargement du calendrier…
          <a href="https://cal.com/{CAL_LINK}" target="_blank" rel="noopener">Ouvrir le calendrier dans un nouvel onglet</a></div>
      </div>
    </div>
    <p class="cal-note reveal">{I["clock"]} Rendez-vous de 20 minutes · confirmation immédiate par e-mail ·
      <a href="https://cal.com/{CAL_LINK}" target="_blank" rel="noopener">ouvrir dans un nouvel onglet</a></p>
  </div>
</section>'''


# ======================= Pages =======================
def index():
    slides = [("hero-verre", "Façade vitrée d'immeubles de bureaux reflétant le ciel"),
              ("hero-bureau", "Espace de bureaux lumineux et impeccable"),
              ("hero-salon", "Salon lumineux et parfaitement entretenu")]
    slides_html = "".join(
        f'<div class="hero-slide{" active" if n == 0 else ""}">{img(k, a, 2000, 1333, eager=(n == 0))}</div>'
        for n, (k, a) in enumerate(slides))
    dots = "".join(
        f'<button type="button" class="{"active" if n == 0 else ""}" aria-label="Image {n + 1}"></button>'
        for n in range(len(slides)))
    proofs = "".join(f'<div>{I[i]}<span>{t}</span></div>' for i, t, _ in PROMISES)

    items, panels = [], []
    for n, (k, i, t, who, short, long, bullets, im) in enumerate(SERVICES):
        active = " active" if n == 0 else ""
        items.append(f'''
        <li class="explorer-item{active}">
          <a href="services.html#{k}" aria-expanded="{'true' if n == 0 else 'false'}"><h3>{t}</h3><span class="go">{I["arrow"]}</span></a>
          <div class="desc"><div><div class="inner">{img(im, t, 1400, 934)}<p>{short}</p><a class="link-arrow" href="services.html#{k}">Découvrir ce service {I["arrow"]}</a></div></div></div>
        </li>''')
        panels.append(f'''
        <div class="stage-panel{active}">{img(im, t, 1400, 934)}
          <div class="stage-copy"><span class="tag">{who}</span><h3>{t}</h3><p>{short}</p><a class="link-arrow" href="services.html#{k}" tabindex="-1">Découvrir ce service {I["arrow"]}</a></div>
        </div>''')

    return head("Kayeli's King Net — Entreprise de nettoyage pour particuliers et professionnels",
                "Kayeli's King Net : ménage à domicile et en entreprise, nettoyage industriel, vitres, bureaux, remise en état après travaux. Devis gratuit et intervention rapide.",
                "index.html") + f'''
<section class="hero on-dark">
  <div class="hero-slides">{slides_html}</div>
  <div class="container hero-grid">
    <div class="crown-stage" aria-hidden="true">
      <div class="crown-glow"></div>
      <div class="crown3d" data-crown><div class="crown-fallback">{CROWN_SPIN}</div></div>
      <div class="crown-floor"></div>
    </div>
    <div class="hero-content">
      <p class="eyebrow fade-up">{I["crown"]} Propreté • Confiance • Excellence</p>
      <h1><span class="line"><span>Un espace propre,</span></span><span class="line"><span class="gold-text i">c’est un esprit serein.</span></span></h1>
      <p class="hero-for fade-up d1">Nettoyage professionnel pour vos
        <span class="rotator"><span class="on">bureaux</span><span>maisons</span><span>vitres</span><span>chantiers</span><span>appartements</span><span>locaux</span></span>
      </p>
      <p class="lead fade-up d2">Ménage à domicile et en entreprise, sites industriels, vitres, remise en état après travaux&nbsp;: Kayeli’s King Net prend soin de vos lieux avec l’exigence d’un service royal.</p>
      <div class="hero-actions fade-up d3">
        <a class="btn btn-gold magnetic" href="devis.html">{I["doc"]} Demander un devis gratuit</a>
        <a class="btn btn-ghost" href="tel:{TEL1}">{I["phone"]} {TEL1H}</a>
        <a class="btn btn-ghost" href="tel:{TEL2}">{I["phone"]} {TEL2H}</a>
      </div>
    </div>
    <div class="hero-bottom fade-up d4">
      <div class="hero-proofs">{proofs}</div>
      <div class="hero-dots" role="group" aria-label="Choisir l’image de fond">{dots}</div>
    </div>
  </div>
</section>
{marquee()}

<section class="section bg-white">
  <div class="container intro">
    <div>
      <p class="eyebrow reveal">{I["crown"]} Kayeli’s King Net</p>
      <p class="big split-words">Chez nous, chaque client est traité comme <em>un roi</em>. Nous soignons chaque détail pour vous rendre un lieu impeccable, sain et accueillant, <em>chez vous comme au travail</em>.</p>
      <a class="link-arrow reveal" href="a-propos.html">Découvrir notre histoire {I["arrow"]}</a>
    </div>
    <div class="stats reveal">
      <div class="stat"><strong data-count="6">6</strong><span>domaines d’intervention</span></div>
      <div class="stat"><strong>0<small>€</small></strong><span>pour votre devis, sans engagement</span></div>
      <div class="stat"><strong data-count="2">2</strong><span>lignes directes pour vous répondre</span></div>
      <div class="stat"><strong>100<small>%</small></strong><span>sur mesure, selon vos besoins</span></div>
    </div>
  </div>
</section>

<section class="section bg-navy on-dark grain" id="services">
  <div class="container">
    <div class="head">
      <div><p class="eyebrow reveal">{I["crown"]} Nos services</p><h2 class="reveal">Une solution pour <span class="gold-text i">chaque espace</span></h2></div>
      <p class="reveal" style="--d:.1s">Du studio au site industriel, nous adaptons nos méthodes, notre matériel et notre planning à votre lieu. Sélectionnez un service pour le découvrir.</p>
    </div>
    <div class="explorer">
      <ul class="explorer-list reveal">{"".join(items)}
      </ul>
      <div class="explorer-stage reveal" style="--d:.15s" aria-hidden="true">{"".join(panels)}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="head center">
      <p class="eyebrow reveal">{I["crown"]} Pour qui&nbsp;?</p>
      <h2 class="reveal">Particuliers ou professionnels, <span class="i" style="color:var(--gold-600)">un même niveau d’exigence</span></h2>
    </div>
    <div style="text-align:center" class="reveal">
      <div class="switch" role="tablist" aria-label="Type de client">
        <span class="pill" aria-hidden="true"></span>
        <button type="button" role="tab" id="tab-part" aria-controls="panel-part" aria-selected="true">{I["user"]} Particuliers</button>
        <button type="button" role="tab" id="tab-pro" aria-controls="panel-pro" aria-selected="false" tabindex="-1">{I["briefcase"]} Professionnels</button>
      </div>
    </div>
    <div class="aud-panel" id="panel-part" role="tabpanel" aria-labelledby="tab-part">
      <div class="aud-media">{img("logements", "Intervenante passant l'aspirateur sur un pouf dans un appartement")}
        <div class="float-card floaty"><span class="ico">{I["home"]}</span><span><strong>Chez vous</strong><small>Appartements, maisons, studios</small></span></div>
      </div>
      <div>
        <h3 style="font-size:clamp(1.7rem,3vw,2.4rem)">Profitez d’un intérieur impeccable, sans y passer vos week-ends</h3>
        <p class="lead">Ménage régulier, grand nettoyage, préparation d’un état des lieux ou remise en état après travaux&nbsp;: nous intervenons chez vous avec respect et discrétion.</p>
        <ul class="checks">
          <li>Ménage ponctuel ou régulier, à la fréquence de votre choix</li>
          <li>Vitres, cuisine, sanitaires, sols&nbsp;: tout est pris en charge</li>
          <li>Emménagement, déménagement, état des lieux</li>
          <li>Le respect de votre intérieur et de votre intimité</li>
        </ul>
        <a class="btn btn-navy magnetic" href="devis.html?service=logements">Devis pour mon logement {I["arrow"]}</a>
      </div>
    </div>
    <div class="aud-panel" id="panel-pro" role="tabpanel" aria-labelledby="tab-pro" hidden>
      <div class="aud-media">{img("pro-entretien", "Agent d'entretien lavant le sol d'un couloir professionnel")}
        <div class="float-card floaty"><span class="ico">{I["office"]}</span><span><strong>Vos locaux</strong><small>Bureaux, commerces, sites industriels</small></span></div>
      </div>
      <div>
        <h3 style="font-size:clamp(1.7rem,3vw,2.4rem)">Des locaux impeccables, une image professionnelle</h3>
        <p class="lead">Nous assurons l’entretien de vos bureaux, commerces et sites industriels selon un cahier des charges défini avec vous, sans perturber votre activité.</p>
        <ul class="checks">
          <li>Créneaux tôt le matin, en soirée ou hors horaires d’ouverture</li>
          <li>Entretien régulier ou interventions ponctuelles</li>
          <li>Nettoyage de fin de chantier avant livraison</li>
          <li>Un interlocuteur dédié et réactif</li>
        </ul>
        <a class="btn btn-navy magnetic" href="professionnels.html">Voir l’offre professionnels {I["arrow"]}</a>
      </div>
    </div>
  </div>
</section>

<section class="section bg-navy on-dark grain">
  <div class="container">
    <div class="head">
      <div><p class="eyebrow reveal">{I["crown"]} Comment ça marche</p><h2 class="reveal">Votre lieu impeccable <span class="gold-text i">en 4 étapes</span></h2></div>
      <p class="reveal" style="--d:.1s">Simple, rapide et transparent, du premier appel jusqu’au résultat final.</p>
    </div>
    <div class="timeline">
      <div class="timeline-line" aria-hidden="true"><span></span></div>
      <div class="tl-step reveal"><span class="dot">1</span><h3>Vous nous contactez</h3><p>Par téléphone, par e-mail ou via le formulaire de devis en ligne.</p></div>
      <div class="tl-step reveal" style="--d:.1s"><span class="dot">2</span><h3>Nous évaluons le besoin</h3><p>Type de lieu, surface, fréquence, contraintes&nbsp;: nous faisons le point ensemble.</p></div>
      <div class="tl-step reveal" style="--d:.2s"><span class="dot">3</span><h3>Devis gratuit</h3><p>Vous recevez une proposition claire et sans engagement.</p></div>
      <div class="tl-step reveal" style="--d:.3s"><span class="dot">4</span><h3>Nous intervenons</h3><p>À la date convenue, avec soin, sérieux et ponctualité.</p></div>
    </div>
  </div>
</section>

<section class="section bg-white">
  <div class="container">
    <div class="head">
      <div><p class="eyebrow reveal">{I["crown"]} Nos engagements</p><h2 class="reveal">Ce que vous pouvez <span class="i" style="color:var(--gold-600)">attendre de nous</span></h2></div>
      <p class="reveal" style="--d:.1s">Quatre promesses simples, tenues à chaque intervention.</p>
    </div>
    {features()}
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="frame-gold reveal">
      <div class="media" style="aspect-ratio:480/620"><img src="assets/img/equipe-kayelis-portrait.jpg" width="480" height="620" alt="Intervenante Kayeli's King Net en tenue aux couleurs de l'entreprise" loading="lazy"></div>
      <div class="float-card floaty"><span class="ico">{I["thumb"]}</span><span><strong>Devis gratuit</strong><small>Réponse rapide, sans engagement</small></span></div>
    </div>
    <div>
      <p class="eyebrow reveal">{I["crown"]} L’esprit Kayeli’s</p>
      <h2 class="reveal">La propreté, avec <span class="gold-text i">l’exigence d’un service royal</span></h2>
      <p class="lead reveal">Chaque intervention est menée avec rigueur et discrétion. Que vous ayez besoin d’un ménage régulier, de l’entretien de vos bureaux ou d’une remise en état après chantier, nous vous apportons un résultat net et durable.</p>
      <blockquote class="quote-block reveal">« Votre partenaire propreté en toute confiance&nbsp;! »</blockquote>
      <div class="reveal" style="display:flex;gap:1rem;flex-wrap:wrap">
        <a class="btn btn-navy magnetic" href="a-propos.html">Qui sommes-nous {I["arrow"]}</a>
        <a class="btn btn-line" href="contact.html">Nous contacter</a>
      </div>
    </div>
  </div>
</section>
{booking()}
{cta()}
''' + foot('index')


def services():
    side = "".join(f'<li><a href="#{s[0]}">{s[2]}</a></li>' for s in SERVICES)
    chips = "".join(f'<a href="#{s[0]}">{s[2]}</a>' for s in SERVICES)
    blocks = []
    for n, (k, i, t, who, short, long, bullets, im) in enumerate(SERVICES):
        w, h = 1400, 934
        blocks.append(f'''
      <article class="svc" id="{k}">
        <div class="svc-media reveal-img">{img(im, t, w, h)}<span class="idx">{I[i]}</span></div>
        <div class="reveal">
          <span class="for">0{n + 1} — {who}</span>
          <h2>{t}</h2>
          <p class="lead" style="font-size:1.12rem">{long}</p>
          <ul class="checks">{"".join(f"<li>{b}</li>" for b in bullets)}</ul>
          <a class="btn btn-navy magnetic" href="devis.html?service={k}">Devis pour ce service {I["arrow"]}</a>
        </div>
      </article>''')
    return head("Nos services de nettoyage — Kayeli's King Net",
                "Ménage à domicile et en entreprise, nettoyage industriel, nettoyage de vitres, bureaux et locaux professionnels, remise en état après travaux, appartements et maisons.",
                "services.html") + page_hero(
        "Services", "Nos prestations", "Des prestations complètes, <span class='gold-text i'>pour tous vos espaces</span>",
        "Particuliers, entreprises, chantiers ou sites industriels : découvrez nos six domaines d’intervention.",
        "hero-verre", "", f'<nav class="chips-nav fade-up d4" aria-label="Accès rapide aux services">{chips}</nav>') + f'''
{marquee()}
<section class="section bg-white">
  <div class="container svc-layout">
    <aside class="svc-side" aria-label="Sommaire des services">
      <p class="ttl">Sommaire</p>
      <ol>{side}</ol>
      <a class="btn btn-gold btn-sm" href="devis.html">Devis gratuit {I["arrow"]}</a>
    </aside>
    <div>{"".join(blocks)}
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="head center"><p class="eyebrow reveal">{I["crown"]} Nos engagements</p><h2 class="reveal">Le même soin, <span class="i" style="color:var(--gold-600)">quel que soit le service</span></h2></div>
    {features()}
  </div>
</section>
{cta("Vous ne trouvez pas <span class='gold-text i'>votre besoin&nbsp;?</span>", "Chaque lieu est unique. Décrivez-nous votre situation, nous construisons une prestation sur mesure.", "tour")}
''' + foot()


def pro():
    sectors = [("office", "Bureaux & sièges", "Open spaces, bureaux individuels, salles de réunion, espaces d’accueil.", "bureaux", 1400, 902),
               ("building", "Commerces & cabinets", "Boutiques, vitrines, cabinets et lieux recevant du public.", "commerces", 1400, 933),
               ("factory", "Sites industriels", "Ateliers, entrepôts, zones de production et de stockage.", "industriel", 1400, 788),
               ("spray", "Chantiers", "Nettoyage de fin de chantier et remise en état avant livraison.", "chantier", 1100, 1649)]
    sec = "".join(
        f'<a class="sector reveal" style="--d:{n * 0.08:.2f}s" href="devis.html?service={"bureaux" if n < 2 else ("industriel" if n == 2 else "travaux")}">{img(im, "", w, h)}<div class="badge-ico gold">{I[i]}</div><h3>{t}</h3><p>{d}</p></a>'
        for n, (i, t, d, im, w, h) in enumerate(sectors))
    pro_svcs = [s for s in SERVICES if s[0] in ("menage", "industriel", "vitres", "bureaux", "travaux")]
    items = "".join(f'''
        <li class="explorer-item{" active" if n == 0 else ""}">
          <a href="services.html#{s[0]}" aria-expanded="{'true' if n == 0 else 'false'}"><h3>{s[2]}</h3><span class="go">{I["arrow"]}</span></a>
          <div class="desc"><div><div class="inner">{img(s[7], s[2], 1400, 934)}<p>{s[4]}</p><a class="link-arrow" href="services.html#{s[0]}">Découvrir ce service {I["arrow"]}</a></div></div></div>
        </li>''' for n, s in enumerate(pro_svcs))
    panels = "".join(f'''
        <div class="stage-panel{" active" if n == 0 else ""}">{img(s[7], s[2], 1400, 934)}
          <div class="stage-copy"><span class="tag">{s[3]}</span><h3>{s[2]}</h3><p>{s[4]}</p></div>
        </div>''' for n, s in enumerate(pro_svcs))
    return head("Nettoyage de bureaux et locaux professionnels — Kayeli's King Net",
                "Entretien de bureaux, locaux professionnels, commerces et sites industriels, nettoyage de fin de chantier. Prestations ponctuelles ou régulières, devis gratuit.",
                "professionnels.html") + page_hero(
        "Professionnels", "Entreprises & collectivités", "Des locaux impeccables, <span class='gold-text i'>une image professionnelle</span>",
        "Confiez l’entretien de vos espaces de travail à une équipe sérieuse et réactive, pour vous concentrer sur votre activité.",
        "hero-bureau", "", f'<div class="hero-actions fade-up d4"><a class="btn btn-gold magnetic" href="devis.html?service=bureaux">{I["doc"]} Devis entreprise gratuit</a><a class="btn btn-ghost" href="tel:{TEL1}">{I["phone"]} {TEL1H}</a><a class="btn btn-ghost" href="tel:{TEL2}">{I["phone"]} {TEL2H}</a></div>') + f'''
<section class="section">
  <div class="container">
    <div class="head">
      <div><p class="eyebrow reveal">{I["crown"]} Vos locaux</p><h2 class="reveal">Tous types <span class="i" style="color:var(--gold-600)">d’espaces professionnels</span></h2></div>
      <p class="reveal" style="--d:.1s">Quel que soit votre secteur, nous adaptons nos méthodes à vos surfaces, vos contraintes et vos horaires.</p>
    </div>
    <div class="sectors">{sec}</div>
  </div>
</section>

<section class="section bg-white">
  <div class="container split">
    <div>
      <p class="eyebrow reveal">{I["crown"]} Une prestation sur mesure</p>
      <h2 class="reveal">Un contrat adapté à <span class="gold-text i">votre rythme</span></h2>
      <p class="lead reveal">Horaires d’ouverture, flux de visiteurs, surfaces sensibles&nbsp;: nous définissons avec vous le contenu de la prestation, la fréquence de passage et les créneaux d’intervention, pour ne jamais gêner vos équipes.</p>
      <ul class="checks reveal">
        <li>Interventions ponctuelles ou entretien régulier</li>
        <li>Créneaux tôt le matin, en soirée ou hors horaires d’ouverture</li>
        <li>Cahier des charges établi avec vous, pièce par pièce</li>
        <li>Interlocuteur dédié et réactif en cas de besoin urgent</li>
      </ul>
      <a class="btn btn-gold magnetic reveal" href="devis.html?service=bureaux">{I["doc"]} Demander un devis entreprise</a>
    </div>
    <div class="frame-gold reveal">
      <div class="media" style="aspect-ratio:4/5">{img("open-space", "Bureaux professionnels modernes et entretenus", 1400, 891)}</div>
      <div class="float-card floaty"><span class="ico">{I["calendar"]}</span><span><strong>Planning flexible</strong><small>Adapté à vos horaires d’activité</small></span></div>
    </div>
  </div>
</section>

<section class="section bg-navy on-dark grain">
  <div class="container">
    <div class="head">
      <div><p class="eyebrow reveal">{I["crown"]} Prestations professionnelles</p><h2 class="reveal">Ce que nous <span class="gold-text i">prenons en charge</span></h2></div>
      <p class="reveal" style="--d:.1s">Sélectionnez une prestation pour la découvrir.</p>
    </div>
    <div class="explorer">
      <ul class="explorer-list reveal">{items}
      </ul>
      <div class="explorer-stage reveal" aria-hidden="true">{panels}
      </div>
    </div>
  </div>
</section>

<section class="section bg-white">
  <div class="container">
    <div class="head center"><p class="eyebrow reveal">{I["crown"]} Pourquoi nous choisir</p><h2 class="reveal">Un partenaire <span class="i" style="color:var(--gold-600)">fiable et réactif</span></h2></div>
    {features()}
  </div>
</section>
{cta("Parlons de <span class='gold-text i'>vos locaux</span>", "Obtenez une proposition adaptée à votre entreprise, gratuitement et sans engagement.", "hero-verre")}
''' + foot()


def about():
    vals = [("Propreté", "Un résultat net et visible, dans les moindres détails : c’est le cœur de notre métier."),
            ("Confiance", "Vous nous ouvrez votre domicile ou vos locaux. Nous y agissons avec respect, discrétion et honnêteté."),
            ("Excellence", "Nous visons le meilleur à chaque intervention, avec rigueur et constance.")]
    v = "".join(f'<div class="value reveal" style="--d:{n * 0.1:.1f}s"><span class="word gold-text">{t}</span><p>{d}</p></div>' for n, (t, d) in enumerate(vals))
    return head("À propos — Kayeli's King Net, votre partenaire propreté",
                "Kayeli's King Net, entreprise de nettoyage pour particuliers et professionnels. Nos valeurs : propreté, confiance, excellence.",
                "a-propos.html") + page_hero(
        "À propos", "Qui sommes-nous", "Votre partenaire propreté <span class='gold-text i'>en toute confiance</span>",
        "Une entreprise de nettoyage portée par une conviction simple : un espace propre, c’est un esprit serein.",
        "hero-salon", "") + f'''
<section class="section bg-white">
  <div class="container split">
    <div>
      <p class="eyebrow reveal">{I["crown"]} Notre histoire</p>
      <h2 class="reveal">Le nettoyage, avec <span class="gold-text i">une exigence royale</span></h2>
      <p class="lead reveal">Kayeli’s King Net est née d’une envie&nbsp;: offrir aux particuliers comme aux entreprises un service de nettoyage sur lequel on peut vraiment compter.</p>
      <p class="reveal">Un service où l’on soigne les détails, où l’on respecte les lieux et les personnes, et où la parole donnée est tenue. La couronne de notre nom n’est pas là par hasard&nbsp;: elle symbolise le niveau d’exigence que nous nous fixons. Chaque client mérite d’être traité comme un roi, et chaque lieu d’être rendu impeccable.</p>
      <p class="reveal">Du ménage à domicile à l’entretien de bureaux, du nettoyage industriel à la remise en état après travaux, nous mettons la même énergie et le même sérieux dans chaque mission.</p>
    </div>
    <div class="frame-gold reveal">
      <div class="media" style="aspect-ratio:480/760"><img src="assets/img/equipe-kayelis.jpg" width="480" height="960" alt="Intervenante Kayeli's King Net, bras croisés, devant un immeuble de bureaux" loading="lazy" style="object-position:top"></div>
      <div class="float-card floaty"><span class="ico">{I["shield"]}</span><span><strong>Sérieux & professionnalisme</strong><small>À chaque intervention</small></span></div>
    </div>
  </div>
</section>

<section class="section bg-navy on-dark grain">
  <div class="container">
    <div class="head">
      <div><p class="eyebrow reveal">{I["crown"]} Nos valeurs</p><h2 class="reveal">Trois mots qui guident <span class="gold-text i">chaque intervention</span></h2></div>
      <p class="reveal" style="--d:.1s">Ils sont inscrits sous notre nom, et nous les appliquons à chaque passage.</p>
    </div>
    <div class="values">{v}</div>
  </div>
</section>

<section class="section bg-white">
  <div class="container">
    <div class="head"><div><p class="eyebrow reveal">{I["crown"]} Nos engagements</p><h2 class="reveal">Des promesses <span class="i" style="color:var(--gold-600)">simples et tenues</span></h2></div></div>
    {features()}
  </div>
</section>

<section class="section mantra">
  <div class="container">
    <blockquote class="split-words">« Un espace propre, c’est un esprit serein. »</blockquote>
    <cite class="reveal">Kayeli’s King Net</cite>
  </div>
</section>
{cta()}
''' + foot()


def devis():
    choices = "".join(
        f'<label class="choice"><input type="checkbox" name="services" value="{s[0]}" data-title="{s[2]}"><span class="box">{I[s[1]]}<span>{s[2]}</span></span></label>'
        for s in SERVICES)
    def radio_row(name, label, opts, icons=None):
        return "".join(
            f'<label class="choice"><input type="radio" name="{name}" value="{o}"{" required" if n == 0 else ""}><span class="box">{I[icons[n]] if icons else ""}<span>{o}</span></span></label>'
            for n, o in enumerate(opts))
    return head("Devis gratuit — Kayeli's King Net",
                "Demandez votre devis de nettoyage gratuit et sans engagement : ménage, bureaux, vitres, nettoyage industriel, fin de chantier, appartements et maisons.",
                "devis.html") + page_hero(
        "Devis gratuit", "Gratuit et sans engagement", "Votre devis <span class='gold-text i'>en 3 étapes</span>",
        "Décrivez votre besoin en moins de deux minutes : nous revenons vers vous rapidement avec une proposition adaptée.",
        "facade", "", tall=True) + f'''
<section class="section" style="padding-top:0">
  <div class="container form-shell overlap">
    <div class="form-card reveal">
      <form data-mailto="{EMAIL}" data-w3f="{W3F_KEY}" data-subject="Demande de devis" data-steps novalidate>
        <ol class="stepper" aria-label="Étapes du formulaire">
          <li class="current" aria-current="step"><div class="bar"><span></span></div><span class="lbl">1. Votre besoin</span></li>
          <li><div class="bar"><span></span></div><span class="lbl">2. Le lieu</span></li>
          <li><div class="bar"><span></span></div><span class="lbl">3. Vos coordonnées</span></li>
        </ol>

        <div class="step-pane">
          <p class="step-title">Quel(s) service(s) vous intéresse(nt)&nbsp;?</p>
          <fieldset class="field" name="services" data-label="Services souhaités" data-min-checked="1">
            <legend class="sr-only">Services souhaités</legend>
            <div class="choice-grid">{choices}</div>
            <p class="err">Choisissez au moins un service.</p>
          </fieldset>
          <fieldset class="field" style="margin-top:1.8rem" data-label="Type de client">
            <legend class="legend">Vous êtes <span class="req">*</span></legend>
            <div class="choice-row">{radio_row("type", "Vous êtes", ["Particulier", "Entreprise / professionnel", "Syndic / gestionnaire", "Autre"], ["user", "briefcase", "building", "sparkle"])}</div>
            <p class="err">Indiquez le type de client.</p>
          </fieldset>
          <div class="form-nav"><span class="spacer"></span><button class="btn btn-gold magnetic" type="button" data-next>Continuer {I["arrow"]}</button></div>
        </div>

        <div class="step-pane" hidden>
          <p class="step-title">Parlez-nous du lieu</p>
          <div class="form-grid">
            <div class="field"><label for="ville">Ville / code postal <span class="req">*</span></label><input id="ville" name="ville" data-label="Lieu d'intervention" autocomplete="address-level2" required><p class="err">Indiquez la ville ou le code postal.</p></div>
            <div class="field"><label for="surface">Surface approximative (m²)</label><input id="surface" name="surface" data-label="Surface (m²)" inputmode="numeric"></div>
            <div class="field"><label for="frequence">Fréquence</label>
              <select id="frequence" name="frequence" data-label="Fréquence">
                <option value="">Choisir…</option><option>Intervention ponctuelle</option><option>Chaque semaine</option><option>Plusieurs fois par semaine</option><option>Chaque mois</option><option>À définir ensemble</option>
              </select></div>
            <div class="field"><label for="date">Date souhaitée</label><input id="date" name="date" data-label="Date souhaitée" placeholder="Dès que possible, le 15…"></div>
            <div class="field full"><label for="message">Décrivez votre besoin <span class="req">*</span></label><textarea id="message" name="message" data-label="Description du besoin" required placeholder="Type de lieu, nombre de pièces, état actuel, contraintes d’accès ou d’horaires…"></textarea><p class="err">Décrivez brièvement votre besoin.</p></div>
          </div>
          <div class="form-nav"><button class="btn btn-line" type="button" data-prev>Retour</button><button class="btn btn-gold magnetic" type="button" data-next>Continuer {I["arrow"]}</button></div>
        </div>

        <div class="step-pane" hidden>
          <p class="step-title">Comment vous recontacter&nbsp;?</p>
          <div class="recap"><p class="rt">Récapitulatif</p><dl data-recap></dl></div>
          <div class="form-grid">
            <div class="field"><label for="nom">Nom et prénom <span class="req">*</span></label><input id="nom" name="nom" data-label="Nom" autocomplete="name" required><p class="err">Indiquez votre nom.</p></div>
            <div class="field"><label for="societe">Société (si professionnel)</label><input id="societe" name="societe" data-label="Société" autocomplete="organization"></div>
            <div class="field"><label for="tel">Téléphone <span class="req">*</span></label><input id="tel" name="tel" type="tel" data-label="Téléphone" autocomplete="tel" required pattern="[\\d\\s+.\\-\\(\\)]{{8,}}"><p class="err">Indiquez un numéro valide.</p></div>
            <div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" data-label="E-mail" autocomplete="email"><p class="err">Adresse e-mail invalide.</p></div>
            <div class="hp" aria-hidden="true"><label for="website">Ne pas remplir</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
            <div class="full consent"><input id="rgpd" type="checkbox" required><label for="rgpd">J’accepte que ces informations soient utilisées pour me recontacter au sujet de ma demande de devis. <a href="confidentialite.html">En savoir plus</a></label></div>
          </div>
          <div class="form-nav"><button class="btn btn-line" type="button" data-prev>Retour</button><button class="btn btn-gold magnetic" type="submit">{I["doc"]} Envoyer ma demande</button></div>
          <p class="form-note">En cliquant sur « Envoyer », votre messagerie s’ouvre avec votre demande préremplie.</p>
          <div class="form-status" role="status" aria-live="polite"></div>
        </div>
      </form>
    </div>
    <aside class="aside-dark reveal" style="--d:.1s">
      <h3>Et ensuite&nbsp;?</h3>
      <ol class="steps-mini">
        <li>Nous étudions votre demande</li>
        <li>Nous vous recontactons rapidement pour préciser le besoin</li>
        <li>Vous recevez un devis gratuit et sans engagement</li>
        <li>Nous planifions l’intervention à votre convenance</li>
      </ol>
      <hr>
      <p style="margin-bottom:.4rem">Vous préférez nous appeler&nbsp;?</p>
      <a class="tel" href="tel:{TEL1}">{I["phone"]} {TEL1H}</a>
      <a class="tel" href="tel:{TEL2}">{I["phone"]} {TEL2H}</a>
      <hr>
      <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
    </aside>
  </div>
</section>
{booking("Préférez un <span class='gold-text i'>échange rapide&nbsp;?</span>", "Réservez un rendez-vous de 20 minutes : choisissez votre type d’intervention, nous vous rappelons au créneau choisi pour préparer votre devis.")}
''' + foot()


def contact():
    faq = [
        ("Le devis est-il vraiment gratuit ?", "Oui. Le devis est gratuit et sans engagement : vous décidez ensuite librement de donner suite ou non."),
        ("Intervenez-vous chez les particuliers et les entreprises ?", "Oui. Nous intervenons aussi bien au domicile des particuliers (appartements, maisons) que dans les bureaux, commerces, locaux professionnels et sites industriels."),
        ("Proposez-vous des prestations régulières ?", "Oui. Nous réalisons des interventions ponctuelles (grand nettoyage, fin de chantier, état des lieux) comme des prestations d’entretien régulier, à la fréquence de votre choix."),
        ("Dans quel délai pouvez-vous intervenir ?", "La réactivité fait partie de nos engagements. Indiquez-nous vos dates lors de votre demande : nous vous proposons le créneau le plus proche possible."),
        ("Comment est établi le prix ?", "Le tarif dépend du type de lieu, de la surface, de l’état des locaux et de la fréquence souhaitée. C’est pourquoi nous établissons un devis personnalisé après avoir échangé avec vous."),
        ("Pouvez-vous intervenir en dehors des heures de bureau ?", "Pour les professionnels, nous adaptons nos créneaux à votre activité, y compris tôt le matin ou en soirée, afin de ne pas gêner vos équipes."),
    ]
    fq = "".join(f'''
      <div class="faq-item reveal">
        <h3 style="margin:0;font-size:inherit"><button type="button" aria-expanded="false" aria-controls="faq-{n}" id="faq-b-{n}">{q}<span class="pm" aria-hidden="true"></span></button></h3>
        <div class="faq-panel" id="faq-{n}" role="region" aria-labelledby="faq-b-{n}"><div><p>{a}</p></div></div>
      </div>''' for n, (q, a) in enumerate(faq))
    return head("Contact — Kayeli's King Net",
                f"Contactez Kayeli's King Net au {TEL1H} ou {TEL2H}, ou par e-mail. Devis gratuit pour vos besoins de nettoyage.",
                "contact.html") + page_hero(
        "Contact", "Contactez-nous", "Une question, un besoin&nbsp;? <span class='gold-text i'>Parlons-en.</span>",
        "Notre équipe vous répond par téléphone ou par e-mail. Pour un chiffrage, utilisez notre formulaire de devis gratuit.",
        "tour", "", tall=True) + f'''
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="contact-grid">
      <div class="c-card reveal">
        <div class="badge-ico">{I["phone"]}</div>
        <h3>Par téléphone</h3>
        <a class="big" href="tel:{TEL1}">{TEL1H} {I["arrow"]}</a>
        <a class="big" href="tel:{TEL2}">{TEL2H} {I["arrow"]}</a>
      </div>
      <div class="c-card reveal" style="--d:.08s">
        <div class="badge-ico">{I["mail"]}</div>
        <h3>Par e-mail</h3>
        <a class="big email" href="mailto:{EMAIL}">{EMAIL} {I["arrow"]}</a>
        <button class="copy-btn" type="button" data-copy="{EMAIL}">{I["copy"]}<span>Copier</span></button>
      </div>
      <div class="c-card reveal" style="--d:.16s">
        <div class="badge-ico gold">{I["doc"]}</div>
        <h3>Devis gratuit</h3>
        <p>Décrivez votre besoin en ligne et recevez une proposition sans engagement.</p>
        <a class="btn btn-navy btn-sm magnetic" href="devis.html">Faire ma demande {I["arrow"]}</a>
      </div>
    </div>
  </div>
</section>

<section class="section bg-white">
  <div class="container form-shell">
    <div class="form-card reveal">
      <h2>Envoyez-nous un message</h2>
      <form data-mailto="{EMAIL}" data-w3f="{W3F_KEY}" data-subject="Message depuis le site" novalidate>
        <div class="form-grid">
          <div class="field"><label for="c-nom">Nom <span class="req">*</span></label><input id="c-nom" name="nom" data-label="Nom" autocomplete="name" required><p class="err">Indiquez votre nom.</p></div>
          <div class="field"><label for="c-tel">Téléphone</label><input id="c-tel" name="tel" type="tel" data-label="Téléphone" autocomplete="tel"></div>
          <div class="field full"><label for="c-email">E-mail <span class="req">*</span></label><input id="c-email" name="email" type="email" data-label="E-mail" autocomplete="email" required><p class="err">Indiquez une adresse e-mail valide.</p></div>
          <div class="field full"><label for="c-msg">Message <span class="req">*</span></label><textarea id="c-msg" name="message" data-label="Message" required></textarea><p class="err">Écrivez votre message.</p></div>
          <div class="hp" aria-hidden="true"><label for="c-website">Ne pas remplir</label><input id="c-website" name="website" tabindex="-1" autocomplete="off"></div>
          <div class="full consent"><input id="c-rgpd" type="checkbox" required><label for="c-rgpd">J’accepte que mes informations soient utilisées pour répondre à ma demande. <a href="confidentialite.html">En savoir plus</a></label></div>
          <div class="full"><button class="btn btn-gold magnetic" type="submit">{I["mail"]} Envoyer le message</button></div>
        </div>
        <div class="form-status" role="status" aria-live="polite"></div>
      </form>
    </div>
    <aside class="aside-dark reveal" style="--d:.1s">
      <h3 style="font-style:italic">Votre partenaire propreté en toute confiance&nbsp;!</h3>
      <ul class="checks">
        <li>Travail soigné</li><li>Sérieux &amp; professionnalisme</li><li>Intervention rapide</li><li>Devis gratuit</li>
      </ul>
      <a class="btn btn-gold btn-block magnetic" href="devis.html">Demander un devis {I["arrow"]}</a>
    </aside>
  </div>
</section>

{booking()}

<section class="section" id="faq">
  <div class="container">
    <div class="head center"><p class="eyebrow reveal">{I["crown"]} Questions fréquentes</p><h2 class="reveal">Vous vous posez <span class="gold-text i">une question&nbsp;?</span></h2></div>
    <div class="faq">{fq}
    </div>
  </div>
</section>
''' + foot()



def legal_page(fname, crumb, eyebrow, h1, lead, body, title, desc):
    return head(title, desc, fname) + page_hero(crumb, eyebrow, h1, lead, "tour", "") + f'''
<section class="section bg-white">
  <div class="container legal">
{body}
    <p class="legal-date">Dernière mise à jour : {LEGAL_DATE}</p>
  </div>
</section>
''' + foot()


def mentions():
    L = LEGAL
    host = HEBERGEUR or '<mark class="todo">À compléter : nom, adresse et contact de l’hébergeur du site.</mark>'
    body = f'''
    <h2>Éditeur du site</h2>
    <p>Le site Kayeli’s King Net est édité par&nbsp;:</p>
    <ul class="legal-id">
      <li><strong>Exploitant</strong> <span>{L["exploitant"]}, {L["forme"]}</span></li>
      <li><strong>Nom commercial</strong> <span>Kayeli’s King Net ({L["nom_commercial"]})</span></li>
      <li><strong>Adresse</strong> <span>{L["adresse"]}</span></li>
      <li><strong>SIREN</strong> <span>{L["siren"]}</span></li>
      <li><strong>SIRET</strong> <span>{L["siret"]}</span></li>
      <li><strong>Code APE</strong> <span>{L["ape"]}</span></li>
      <li><strong>Téléphone</strong> <span><a href="tel:{TEL1}">{TEL1H}</a> · <a href="tel:{TEL2}">{TEL2H}</a></span></li>
      <li><strong>E-mail</strong> <span><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
    </ul>
    <p><strong>Responsable de la publication&nbsp;:</strong> {L["exploitant"]}.</p>

    <h2>Hébergement</h2>
    <p>{host}</p>

    <h2>Propriété intellectuelle</h2>
    <p>Les textes, le logo, la charte graphique et la mise en page de ce site sont la propriété de Kayeli’s King Net. Toute reproduction ou réutilisation, totale ou partielle, sans autorisation écrite préalable est interdite.</p>
    <p>Les photographies d’illustration proviennent de la banque d’images <a href="https://unsplash.com" target="_blank" rel="noopener">Unsplash</a> et sont utilisées conformément à sa licence. La photographie de l’intervenante en tenue Kayeli’s King Net appartient à l’entreprise.</p>

    <h2>Responsabilité</h2>
    <p>Les informations publiées sur ce site sont fournies à titre indicatif et peuvent évoluer. Les prestations, leurs conditions et leurs tarifs sont précisés dans le devis remis à chaque client. Kayeli’s King Net ne saurait être tenue responsable du contenu des sites tiers vers lesquels ce site renvoie.</p>

    <h2>Données personnelles</h2>
    <p>Le traitement des informations transmises via les formulaires et la prise de rendez-vous est décrit dans notre <a href="confidentialite.html">politique de confidentialité</a>.</p>

    <h2>Droit applicable</h2>
    <p>Les présentes mentions légales sont soumises au droit français.</p>'''
    return legal_page("mentions-legales.html", "Mentions légales", "Informations légales", "Mentions légales",
                      "Les informations relatives à l’éditeur et à l’hébergement du site Kayeli’s King Net.", body,
                      "Mentions légales — Kayeli's King Net",
                      "Mentions légales du site Kayeli's King Net : éditeur, SIRET, hébergement, propriété intellectuelle.")


def confidentialite():
    L = LEGAL
    body = f'''
    <p class="legal-intro">Kayeli’s King Net attache une grande importance à la protection de vos données personnelles. Cette page explique quelles informations nous recueillons, pourquoi, combien de temps nous les conservons et comment exercer vos droits, conformément au Règlement général sur la protection des données (RGPD) et à la loi Informatique et Libertés.</p>

    <h2>Responsable du traitement</h2>
    <p>{L["exploitant"]}, {L["forme"]}, exerçant sous le nom commercial Kayeli’s King Net — {L["adresse"]} — SIRET {L["siret"]}. Contact&nbsp;: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

    <h2>Les données que nous recueillons</h2>
    <ul>
      <li><strong>Demande de devis</strong>&nbsp;: prestations souhaitées, type de client, lieu d’intervention, surface, fréquence, date souhaitée, description du besoin, nom, société, téléphone et, si vous le donnez, e-mail.</li>
      <li><strong>Formulaire de contact</strong>&nbsp;: nom, e-mail, téléphone (facultatif) et message.</li>
      <li><strong>Prise de rendez-vous</strong>&nbsp;: nom, e-mail, téléphone, type d’intervention, mode d’échange et notes éventuelles, ainsi que le créneau choisi.</li>
      <li><strong>Échanges directs</strong>&nbsp;: les informations que vous nous communiquez par téléphone ou par e-mail.</li>
    </ul>
    <p>Nous ne recueillons que les informations utiles pour vous répondre. Les champs marqués d’un astérisque sont nécessaires au traitement de votre demande.</p>

    <h2>Pourquoi nous les utilisons</h2>
    <ul>
      <li>Répondre à vos demandes, établir et suivre vos devis, organiser nos interventions — <em>base légale&nbsp;: mesures précontractuelles et exécution du contrat (art. 6.1.b du RGPD)</em>.</li>
      <li>Gérer les rendez-vous que vous réservez en ligne — <em>même base légale</em>.</li>
      <li>Protéger le site contre les envois automatisés (spam) — <em>base légale&nbsp;: intérêt légitime (art. 6.1.f du RGPD)</em>.</li>
      <li>Respecter nos obligations comptables et fiscales pour les clients — <em>base légale&nbsp;: obligation légale (art. 6.1.c du RGPD)</em>.</li>
    </ul>
    <p>Vos données ne sont ni vendues, ni louées, ni utilisées pour de la publicité ciblée.</p>

    <h2>Qui y a accès</h2>
    <p>Vos données sont destinées uniquement à Kayeli’s King Net. Pour fonctionner, le site fait appel aux prestataires suivants, qui traitent les données pour notre compte&nbsp;:</p>
    <ul>
      <li><strong>Web3Forms</strong> — transmission par e-mail des formulaires de devis et de contact&nbsp;;</li>
      <li><strong>Cal.com</strong> — calendrier de prise de rendez-vous en ligne&nbsp;;</li>
      <li><strong>Google</strong> — messagerie (Gmail), agenda et polices de caractères (Google Fonts)&nbsp;;</li>
      <li>l’hébergeur du site, indiqué dans les <a href="mentions-legales.html">mentions légales</a>.</li>
    </ul>
    <p>Certains de ces prestataires peuvent traiter des données en dehors de l’Union européenne, notamment aux États-Unis. Ces transferts sont encadrés par les garanties prévues par le RGPD (décision d’adéquation de la Commission européenne ou clauses contractuelles types).</p>

    <h2>Combien de temps nous les conservons</h2>
    <ul>
      <li><strong>Demandes sans suite</strong> (devis, contact, rendez-vous)&nbsp;: 3 ans à compter de notre dernier échange.</li>
      <li><strong>Clients</strong>&nbsp;: pendant toute la relation commerciale, puis 3 ans&nbsp;; les pièces comptables (devis acceptés, factures) sont conservées 10 ans, comme l’exige la loi.</li>
    </ul>

    <h2>Cookies</h2>
    <p>Ce site n’utilise aucun cookie publicitaire ni outil de mesure d’audience. Le calendrier de réservation fourni par Cal.com peut utiliser des cookies ou le stockage de votre navigateur strictement nécessaires à son fonctionnement. Le chargement des polices Google Fonts transmet votre adresse IP à Google.</p>

    <h2>Vos droits</h2>
    <p>Vous disposez d’un droit d’accès, de rectification, d’effacement, de limitation, d’opposition et de portabilité de vos données, ainsi que du droit de définir des directives sur leur sort après votre décès. Pour les exercer, écrivez-nous à <a href="mailto:{EMAIL}">{EMAIL}</a> ou par courrier au {L["adresse"]}. Nous vous répondons dans un délai d’un mois.</p>
    <p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez adresser une réclamation à la CNIL&nbsp;: <a href="https://www.cnil.fr" target="_blank" rel="noopener">www.cnil.fr</a>.</p>

    <h2>Sécurité</h2>
    <p>Nous prenons des mesures raisonnables pour protéger vos données&nbsp;: accès limité aux seules personnes qui en ont besoin, comptes protégés par mot de passe et prestataires reconnus.</p>'''
    return legal_page("confidentialite.html", "Politique de confidentialité", "Vos données", "Politique de <span class='gold-text i'>confidentialité</span>",
                      "Comment Kayeli’s King Net recueille, utilise et protège vos données personnelles.", body,
                      "Politique de confidentialité — Kayeli's King Net",
                      "Politique de confidentialité de Kayeli's King Net : données recueillies, finalités, durées de conservation, vos droits.")


PAGES = {"index.html": index, "services.html": services, "professionnels.html": pro,
         "a-propos.html": about, "devis.html": devis, "contact.html": contact,
         "mentions-legales.html": mentions, "confidentialite.html": confidentialite}

if __name__ == "__main__":
    urls = "".join(f"  <url><loc>{SITE}/{'' if n == 'index.html' else n}</loc></url>\n" for n in PAGES)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    for name, fn in PAGES.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(fn())
    print("OK :", ", ".join(PAGES))
    if not HEBERGEUR:
        print("ATTENTION : hébergeur non renseigné (HEBERGEUR dans tools/build.py) — mentions légales incomplètes")
