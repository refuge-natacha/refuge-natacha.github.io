# Relecture « anti-IA » du refuge (16/12/2026)

But : que rien, ni dans les textes ni dans le visuel, ne fasse « généré par une IA ».

## Sources lues

- **Wikipedia, « Signs of AI writing »** (WikiProject AI Cleanup) : https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing. Lue le 16/12/2026, en partie (sommaire, sections « Content » et « Language and grammar »). La page prévient elle-même que ces signes sont des indices, pas des preuves, et qu'il faut corriger le fond, pas seulement le mot. Le tiret cadratin est désormais rangé dans les indices « historiques » (2022 à septembre 2026).
- **`GUIDE_ECRITURE.md`** (`~/claude-kit/socle/`), qui adapte cette page au français (lu le 19/10/2026).
- **925 Studios, « AI Slop Fonts and Gradients »** : https://www.925studios.co/blog/ai-slop-design-tells (article d'agence, 04/12/2026).
- **Alan West, « Why every AI-built website looks the same »** (DEV Community) : https://dev.to/alanwest/why-every-ai-built-website-looks-the-same-blame-tailwinds-indigo-500-3h2p. Selon l'article, le violet vient du bouton indigo par défaut de Tailwind UI (2019), repris partout puis appris par les modèles.

Les deux articles sur le visuel sont des avis de designers, pas des études. Ils décrivent pourtant tous les deux le même tableau.

## Ce qu'on en retient

**Textes** : importance gonflée, ton de brochure, parallélismes négatifs (« ce n'est pas X, c'est Y », « X, pas Y », « pas seulement… »), règle de trois par réflexe, aphorismes creux, attributions vagues, phrases de chatbot (« n'hésite pas »), petits titres au-dessus des titres, points médians « · » pour séparer des morceaux de phrase.

**Visuel** : dégradés violet et indigo, fond lavande, trois cartes arrondies identiques côte à côte, petit surtitre en capitales espacées, ombres floues partout, police Inter, gros bouton plein en dégradé, mot de bienvenue en carte centrée sur un fond flouté.

## Ce que la relecture a trouvé dans le refuge

Ce qui va bien : pas d'Inter (DM Serif Display et Figtree), pas d'emoji décoratif, pas de dégradé sur les boutons, des blagues et des mots déjà resserrés (commit « Mots du refuge revus »). Les textes « envoyables sur Teams » sont volontairement pleins de formules d'entreprise : c'est la blague.

Ce qui fait IA :

1. **Le violet partout.** Fond de page lavande, bordures lavande, gris tirant sur le violet, cailloux lavande, pull violet de la randonneuse, nuit violette. Le décor du jour « Aube rose » (le plus fréquent en hiver) a des montagnes violettes.
2. **Les trois étirements** : trois cartes arrondies identiques, avec un surtitre en capitales espacées (« LA POITRINE »).
3. **Le mot d'accueil** : surtitre « Refuge · ouvert toute l'année », puis un paragraphe qui énumère les fonctions du site comme une brochure.
4. **Les points médians** : « Commencer · 30 s », « Enchaîner les trois · 1 min 40 », « Étirement 1 sur 3 · la poitrine », « Aperçu · Sommet du jour · aube rose », récap du cairn « A · B · C ».
5. **Un commentaire caché en tête du code** (« VOICE… IDEA… PICTURE… COLOUR… ») : c'est la trame type d'une page générée par IA, visible par quiconque affiche le code source.
6. **Quelques phrases** :
   - « C'est une pause, pas une séance de sport. » (X, pas Y)
   - « Ici, on ne parle pas de KPI. On parle de marmottes. » (pas X, Y)
   - « Ce paysage n'est pas qu'un fond d'écran. Essaie le drapeau, pour voir. » (pas seulement X)
   - « Ce drapeau ne représente aucun pays. Juste ta pause. » (pas X, juste Y)
   - « Le mail le plus utile de la journée, c'est celui que tu n'enverras pas pendant cette pause. » (aphorisme)
   - Cairn : « on repart plus léger. Ici, chaque caillou est une casquette du jour » (morale, puis métaphore expliquée)
   - Carnet : « Un nouveau sommet se dresse derrière le refuge chaque jour. […] Reviens demain pour le suivant. » (ton d'appli qui veut qu'on revienne)
   - « Joyeux Noël, Natacha. Le refuge est ton cadeau, et il ne se périme pas. » (le cadeau qui parle de lui)
   - « Lundi matin. Personne n'est vraiment réveillé, toi non plus, et c'est normal. » (« et c'est normal » : ton de coach)
   - Chamois : « Quatre pattes, zéro réunion. » répète le « zéro réunion » du drapeau.
   - Étirement des yeux : « La règle du 20-20-20 : regarder loin, puis rien du tout. » (vague, et faux sur la règle)
   - Citation de Kierkegaard : « pour aller vers le bien-être » sonne comme un magazine bien-être. Laissée telle quelle : le texte danois d'origine (lettre à Henriette Lund, 1847) n'a pas pu être vérifié mot à mot, et on ne retraduit pas sans source.

## Appliqué (validé par Thai le 16/12/2026)

**Visuel**
- Interface sans violet : fond crème (`#f7f3ea`), encre ardoise (`#1f2b38`), lignes et gris chauds ; nuit en bleu nuit (`#0f151d`).
- Décors : montagnes ardoise pour « Aube rose », brun-gris pour « Ciel de feu », un peu moins prune pour « Aube dorée ». « Lavande » reste un décor parmi d'autres.
- Cailloux du cairn en granit, pull de la randonneuse vert sapin, cheveux bruns, bureau en bois, parois du jeu en gris-bleu.
- Étirements : plus de cadres, colonnes séparées par un trait fin ; « pour la nuque » à la place de « LA NUQUE ».
- Mot d'accueil sans surtitre, bouton « Entrer » à droite.
- Plus aucun « · » : parenthèses (« Commencer (30 s) »), virgules, « et » dans le récap du cairn.
- Note « VOICE / IDEA / PICTURE… » retirée du code.

**Textes** : les phrases listées plus haut, remplacées comme suit.
- « Personne ne compte les points. » ; « Au refuge, le seul indicateur suivi, c'est le nombre de marmottes. » ; « Clique sur le drapeau, là-haut. Pour voir. » ; « Ni aucun service. » ; « Ce cadeau-là ne prend pas de place dans le placard. » ; « …la machine à café non plus. » ; « Quatre pattes, aucun agenda partagé. » ; « Règle du 20-20-20 : toutes les 20 minutes, 20 secondes à regarder au loin. Ici, on ajoute dix secondes les yeux fermés. »
- Supprimé : « Le mail le plus utile de la journée… ».
- Cairn, carnet et mot d'accueil réécrits plus courts.

**Pas touché** : blagues, citations (sauf constat sur Kierkegaard), textes « envoyables sur Teams », polices.

## Pour la suite

Avant d'ajouter un texte : pas de « X, pas Y », pas de « n'est pas que », pas de morale en fin de phrase, pas de « · ». Avant de toucher aux couleurs : pas de violet ni de lavande dans l'interface.
