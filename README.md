# Kayeli's King Net — site vitrine

Site statique (HTML/CSS/JS, sans dépendance ni build) de l'entreprise de nettoyage Kayeli's King Net.

## Pages
- `index.html` — Accueil
- `services.html` — Les 6 services (ancres `#menage`, `#industriel`, `#vitres`, `#bureaux`, `#travaux`, `#logements`)
- `professionnels.html` — Offre entreprises
- `a-propos.html` — Présentation et valeurs
- `devis.html` — Demande de devis gratuit (`devis.html?service=vitres` présélectionne un service)
- `contact.html` — Coordonnées, formulaire et FAQ

## Formulaires
Le site étant statique, les formulaires ouvrent la messagerie du visiteur avec un e-mail prérempli vers kayelisknet@gmail.com.
Pour un envoi direct (sans messagerie), brancher un service de formulaire ou une petite API.

## Aperçu local
```
python3 -m http.server 8000
```

## À compléter avant mise en ligne
- Page mentions légales (raison sociale, SIRET, adresse, hébergeur) — obligatoire en France
- Zone d'intervention (ville / département)
- Nom de domaine (balises canonical, sitemap)
