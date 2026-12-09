# Kayeli's King Net — site vitrine

Site statique (HTML/CSS/JS, sans dépendance) de l'entreprise de nettoyage Kayeli's King Net.
Palette du flyer : bleu nuit / bleu roi + or. Polices : Playfair Display + Manrope.

## Pages
Pages légales : `mentions-legales.html` et `confidentialite.html`. Identité de l'entreprise : constante `LEGAL` dans `tools/build.py`, d'après l'avis de situation SIRENE du 02/12/2026.

- `index.html` — Accueil (diaporama plein écran, services interactifs, particuliers/professionnels, étapes, engagements)
- `services.html` — Les 6 services, sommaire collant avec suivi du défilement
- `professionnels.html` — Offre entreprises
- `a-propos.html` — Histoire et valeurs
- `devis.html` — Demande de devis en 3 étapes (`devis.html?service=vitres` présélectionne un service)
- `contact.html` — Coordonnées, formulaire, FAQ

## Modifier le contenu
Les pages sont générées par `tools/build.py` (textes, services, coordonnées en haut du fichier) :
```
python3 tools/build.py
```
Les fichiers HTML générés sont commités : aucun build n'est nécessaire pour héberger le site.

## Couronne 3D et transitions
- La couronne en or et cristaux de l'accueil est rendue en WebGL (three.js) : source `tools/crown/crown.src.js`, fichier compilé `assets/js/crown.js`. Pour la recompiler : `cd tools/crown && npm install && npm run build`. Sans WebGL, une couronne SVG qui tourne s'affiche à la place.
- La transition « porte » entre les pages est en CSS (`.doors` dans `style.css`) et `main.js`. Elle est désactivée si le visiteur a demandé de réduire les animations.

## Prise de rendez-vous (Cal.com)
Calendrier intégré sur l'accueil, la page Devis et la page Contact (section `#rendez-vous`), lien `kayelis-kingnet/20min`.
- Lien et options : `CAL_LINK` et `CAL_SERVICES` dans `tools/build.py`. Les libellés doivent être identiques aux réponses de la question « service » dans Cal.com, carré de couleur compris.
- `devis.html?service=vitres` présélectionne la prestation dans le calendrier.
- Le script Cal.com n'est chargé qu'à l'approche de la section.

## Formulaires
Les formulaires « Devis » et « Contact » sont envoyés par [Web3Forms](https://web3forms.com) (offre gratuite, 250 envois/mois).
- Clé publique : constante `W3F_KEY` dans `tools/build.py`. L'adresse qui reçoit les e-mails se règle dans le tableau de bord Web3Forms (Settings).
- Champ piège rempli : la demande arrive quand même, avec « [A VERIFIER] » dans l'objet. Aucune demande n'est bloquée.
- Si l'envoi échoue, la messagerie du visiteur s'ouvre avec un e-mail prérempli vers kayelisknet@gmail.com, et les deux numéros s'affichent.

## Aperçu local
```
python3 -m http.server 8000
```

## Photos
`assets/img/photos/` : photos Unsplash (licence Unsplash, usage commercial autorisé, sans attribution obligatoire).
IDs : MnN0VKOPNNs, m0B-uK0GNAM, AgK_XAqSbfk, _E57drbmb20, LdzsHY_6In4, Pk9dZzdNdz8, PBnyuJYIc8I (décors) ;
2NcTLdFHpH8, 68E-dFpOF0g, BuDD1HGco-4, CVcIMnH_7so, UqNEbyRQ660, 5TXz228u4eo, PkFdlMAl85Q, QhPvnuMvtEE, 0FTI9ceTUOc (services)
(page : `https://unsplash.com/photos/<ID>`).
`assets/img/equipe-kayelis*.jpg` : extraits du flyer de l'entreprise.

## À compléter avant mise en ligne
- Mentions légales : renseigner l'hébergeur (constante `HEBERGEUR` dans `tools/build.py`) — le build affiche un avertissement tant qu'il est vide
- Mentions légales : médiateur de la consommation (obligatoire pour les clients particuliers) et mention TVA (ex. « TVA non applicable, art. 293 B du CGI » en franchise) à confirmer
- Zone d'intervention (ville / département)
- Nom de domaine (canonical, sitemap)
