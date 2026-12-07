# Maintenance du site (pour la mise à jour quotidienne)

Le site public est `index.html` (une seule page), reconstruit par `sh _src/build.sh`.
Ne jamais modifier `index.html` à la main : modifier les sources dans `_src/`, puis reconstruire.

## Où est quoi
- `_src/app_head.js` : interface, liste des matières par défaut (SITE.subjects), DEFAULTS (contenu par matière).
- `_src/pronote_part.js` : appli Pronote, « À réviser » (rvList, rvChapters), onglet Documents.
- Contenu : `data_*.js`. Révision Salamat = `rev.py` → `data_rev.js`. Physique ch. 3 = `sig.py` → `data_sig.js` ; maths complexes = `maths.py` → `data_maths.js`
  (lancer `python3 sig.py` ou `python3 maths.py` depuis `_src/`). C++, maths ch. 1, oscilloscope/filtres RC = `data_ami.js`.
- Format d'un chapitre : `{t: titre, h: HTML, a: "nom du chapitre/axe"}`. QCM : `{c, q, o:[bonne réponse d'abord, …], e}`.
  Exercice : `{c, t, q, a}`. Formules : `\(...\)` (KaTeX). Graphiques : `svgplot.py` (images dans `img/plots/`).
- HTML autorisé dans les chapitres : p, b, i, ul, ol, li, h3, h4, table, pre, code, sup, sub, details, summary,
  img (src commençant par img/), a (https:// ou docs/). Le reste est filtré.
- `content.json` : modifications faites en mode admin + cahier de texte (`pages.home__agenda`).
  Une clé `pages["<matiere>__cours"]` REMPLACE le cours par défaut : si on ajoute un chapitre dans les sources,
  vérifier qu'aucune clé ne le masque (sinon y reporter les modifications de l'utilisateur, puis supprimer la clé).
- Cahier de texte : `content.json` → `pages.home__agenda` = liste de `{date:"AAAA-MM-JJ", type:"Devoir|Contrôle|Oral|À savoir", matiere, titre, texte}`.
  Dans `texte`, « bulles 2 à 6 » donne les bulles exactes à réviser ; « pas X » exclut une notion.
- `pronote.json` : mis à jour par la tâche GitHub Actions « Pronote » (ne pas modifier).
- `docs/` : PDF originaux des profs uniquement.

## Règles
- Ton : français simple, pour un étudiant de BTS CIEL 1. Contenus fidèles aux documents des profs, reformulés.
- Jamais de contenu repris tel quel d'un autre site ; jamais de données personnelles dans le dépôt (il est public).
- Toujours `sh _src/build.sh`, puis vérifier qu'il n'y a pas d'erreur, avant de commiter.

## Ce que les profs mettent sur Pronote
- `pronote-cours.json` : le cahier de textes (séances des 60 derniers jours et 14 prochains) : matière, date, prof,
  contenus (titre, texte, catégorie) et pièces jointes.
- `pronote-docs/` : les pièces jointes téléchargées (cours, TD, sujets…), référencées par `fichier` dans pronote-cours.json
  et dans `pronote.json` → devoirs[].fichiers. Les lire pour compléter les chapitres du site.
