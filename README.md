# spokemon-spoc.github.io

Le site de l'équipe SPOKEMON et de son projet, le SPOC : https://spokemon-spoc.github.io

Site statique construit avec Astro. Chaque poussée sur `main` le reconstruit et le publie sur
GitHub Pages en une minute environ.

## Écrire un article

Un article est un fichier Markdown dans `src/content/journal/`. Le nom du fichier devient son
adresse : `cartes-recues.md` sera publié sous `/journal/cartes-recues/`. Il commence par un
en-tête :

```
---
titre: Les cartes sont arrivées
date: 2026-12-10
pole: elec            # meca, elec, info ou equipe
resume: "Une ou deux phrases, reprises dans la liste et dans l'aperçu LinkedIn."
image: /img/cartes-recues.jpg      # facultatif, à déposer dans public/img/
imageAlt: Les cinq cartes posées sur l'établi
casse: false          # true pour la rubrique « Ce qui a cassé »
brouillon: false      # true pour le garder hors du site
---

Le texte, en Markdown.
```

Un article se crée aussi depuis GitHub, dans le navigateur : « Add file », puis « Create new
file » dans `src/content/journal/`.

L'image d'aperçu pour LinkedIn se génère en local, avant de pousser :

```
python outils/og.py
```

Elle va dans `public/og/` ; sans elle, l'article prend l'image du site.

## Modifier le reste

Les données vivent dans `src/data/` : l'équipe et ses liens LinkedIn (`equipe.json`), les jalons de
la frise (`jalons.json`), les exigences et leur statut (`exigences.json`), le carnet des décisions
(`decisions.json`). Les couleurs, polices et espacements sont dans `src/styles/global.css`, et
nulle part ailleurs.

## Lancer le site en local

```
npm install
npm run dev
```

Le site est alors servi sur http://localhost:4321.
