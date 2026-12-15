# Le refuge de Natacha

Petit site offert à Natacha (ma manager) pour un Secret Santa : une page pour souffler entre deux réunions, sur le thème de la montagne. Elle adore la randonnée, elle est très sollicitée, et on la surnomme « le couteau suisse » de la boîte.

- En ligne : https://refuge-natacha.github.io/ (GitHub Pages, dépôt `refuge-natacha/refuge-natacha.github.io`, branche `main`, racine). Adresse choisie le 15/12/2026 pour ne pas montrer le pseudo de Thai (anonymat du Secret Santa).
- Tout le site tient dans **un seul fichier** : `index.html` (HTML + CSS + JS inline, aucune dépendance à part Google Fonts).
- Un QR code imprimé en 3D pointe vers cette adresse : **une fois le QR imprimé, ne plus changer l'URL ni renommer le dépôt ou l'organisation**.
- Une ancienne copie existe en artifact claude.ai ; elle n'est plus la référence. La référence, c'est ce dépôt.

## Règles de contenu (importantes)

- Tout est en français, tutoiement pour Natacha.
- Les blagues sont de **vraies blagues**. Rien de gnangnan, rien de corporate, pas de lèche-bottes.
- Les « mots du refuge » : secs, drôles ou justes, jamais flatteurs.
- Écrire des phrases naturelles, qui ne sonnent pas « IA » (pas de « Plongeons dans… », pas de triplets d'adjectifs, pas de tirets à tout va, pas de formules creuses).
- Citations : domaine public uniquement ; mes propres traductions sont marquées « traduction libre ». Pas de maximes d'école (« Rien ne sert de courir », « Cultiver notre jardin ») : des phrases précises, drôles ou inattendues (Jerome K. Jerome, Lewis Carroll, Chesterton, Whymper, Jules Renard…). Vérifier la formulation exacte et l'auteur avant d'ajouter une citation ; dans le doute, on n'ajoute pas. Attention au domaine public en France : auteur mort depuis plus de 70 ans (pas Guitry avant 2028, pas Saint-Exupéry avant 2032).

## Règles d'interface (acquises après plusieurs itérations)

- La pause doit pouvoir se lancer **sans scroller** (le dock est dans le premier écran, même en 360×640).
- La carte « Le mot du refuge » est visible dès l'arrivée et **ne change jamais de taille** (hauteur fixe, `fitMsg()` réduit la police si besoin).
- Sur mobile (≤ 720 px), la carte ne doit pas cacher la montagne : elle est repliée en bandeau (`#mteaser`) qui ouvre une feuille en bas d'écran.
- Le choix du son doit rester évident (boutons segmentés sur ordinateur, menu « Son : … ▾ » sur téléphone).
- Pas de lien interne en `#ancre` : un écouteur `hashchange` recharge la page (le hash `#jour-AAAA-MM-JJ` sert à prévisualiser un jour sans rien enregistrer).

## Ce que contient la page

- **Décor du jour** : généré à partir de la date (PRNG mulberry32 sur un hash de la date) ; palettes selon la saison, vraie phase de lune, neige et brume aléatoires, givre et neige forcés les 24-25 décembre. Mode nuit.
- **Le paysage se laisse toucher** : drapeau (zone invisible `.fhit` agrandie pour le doigt), soleil ou lune, refuge (fumée), chamois et, la nuit, le ciel (étoile filante) répondent au clic par une bulle (`.sbub`, banque `EGG`). Un des « mots » donne l'indice. `.top` et `.state` laissent passer les clics (`pointer-events:none`, sauf leurs boutons).
- **Mot d'accueil** : à la première visite seulement (clé `refuge-bienvenue`), signé « Ton Secret Santa ». Jamais montré aux tests automatiques (`navigator.webdriver`) ni en aperçu `#jour-…`.
- **Sommet du jour** (panneau jaune) et **carnet** de tampons des sommets visités.
- **Le mot du refuge** : onglets Mot / Blague / Citation (banques `MSG`, `CTX`, `JOKES`, `CIT`).
- **Pauses** : respiration, 3 min, 5 min ; sons synthétisés en Web Audio (vent, ruisseau, feu, cloche…) ; panneau plein écran « Natacha est au refuge ».
- **Le cairn du jour** (remplace le couteau suisse le 15/12/2026) : 6 cailloux = les casquettes du jour (modifiables, suggestions tirées de `CAPS`). Ils sont en tas branlant (« ta journée ») ; un clic lance le caillou sur le cairn (« toc »), ceux du dessus retombent. Cairn complet : une marmotte sort, la pause démarre. Récap le soir, compteur mensuel de cailloux. Deux dispositions : côte à côte, ou tas sur un rebord et cairn en bas (≤ 560 px). Les cailloux du tas tremblent en continu : dans les tests, cliquer avec `force=True`.
- **Le cri de la vallée** (titre affiché : « L'écho de la vallée ») : on écrit ce qui agace, la phrase part floutée, la montagne se réveille et répète un mot (un mot connu de `HEAR`, sinon le dernier mot qui compte), puis l'entend de travers : `HEAR` d'abord, sinon une rime tirée de `RIME` (« priorité » → « thé glacé ? »). La marmotte commente (`HEARD`, ou `MARMOT` si rien n'est compris). Si un son est choisi en haut de page, la montagne le dit aussi à voix haute (`voixEcho`, voix locales de l'ordinateur seulement, jamais une voix en ligne). Version « envoyable sur Teams » ; compteur mensuel. Rien n'est enregistré à part le compteur.
- **Le couloir des sollicitations** : mini-jeu de 30 s (canvas). La randonneuse esquive des « T'as 2 min ? » qui tombent, attrape cafés et chocolats (+150 / +100 m), une marmotte la protège 5 s. Chaque touche lui fait dire « Oui, bien sûr ! » (−100 m). Altitude finale comparée au Sommet du jour, record gardé. Commandes : flèches, Q/D, souris ou doigt. `window.__JEU_S` raccourcit la partie (tests).
- **Étirements** (refaits le 15/12/2026) : 11 exercices au nom montagnard (`EX` : « Le chamois curieux », « Le double menton », « Le sac à dos », « Le sapin dans le vent », « Les gants qu'on enlève »…), rangés en groupes `g` : `h` tête, `b` buste, `m` mains. Chaque jour : un du buste, un de la tête, un au choix parmi le reste. Séance guidée en plein écran avec bips ; les exercices répétés affichent « 2 / 5 » au lieu d'un décompte ; « Ensuite : … » annonce l'exercice suivant ; compteur du mois (`refuge-etir`). Figures = petite randonneuse en bonnet à pompon dessinée en JS (`POSES`, `poseOf`, `drawBody` / `drawFace` / `drawProfile` / `drawHands` / `drawWrist`) : coudes recalculés à chaque image (vers l'extérieur, ou par le haut quand la main dépasse l'épaule), positions interpolées, respiration, clignement, mug qui fume. La figure est un miroir : « droite » dans la consigne = droite de l'écran. `window.__figsvg(k,i)` dessine une position (planche `figs.py`).

Données locales (`localStorage`) : `refuge-ciel`, `refuge-son`, `refuge-vol`, `refuge-kind`, `refuge-deck-*`, `refuge-cimes`, `refuge-cairn`, `refuge-echo`, `refuge-jeu`, `refuge-bienvenue`, `refuge-etir`.

## Tests

Scripts Playwright dans `outils/tests/` (ils ouvrent `index.html` en local et écrivent leurs captures dans `outils/tests/captures/`) :

```
pip install playwright pillow && python3 -m playwright install chromium
sh outils/tests/verifier.sh       # lance tout ; doit finir par « TOUT EST OK » (~3 min)
```

Tout le JavaScript principal partage un même bloc : **chaque nom de fonction doit être unique** (deux `function place()` s'écrasent sans erreur ; `verifier.sh` le contrôle). Le détail de chaque test est écrit dans `outils/tests/captures/journaux/`. Les scripts doivent rester compatibles avec le Python 3.9 du Mac (pas de `\` dans les `{…}` d'une f-string). Les tests un par un :

```
python3 outils/tests/fit.py       # aucun texte qui déborde, sur 4 tailles d'écran
python3 outils/tests/jump.py      # rien ne saute, le bouton de pause tient dans le 1er écran
python3 outils/tests/teaser.py    # carte repliée sur mobile, feuille, Échap, focus
python3 outils/tests/sound.py     # choix du son (ordinateur et téléphone), mémorisation
python3 outils/tests/cairn.py     # cairn complet : tas, cairn, pause, récap, clavier, téléphone
python3 outils/tests/mod3.py      # étirements enchaînés + cri de la vallée
python3 outils/tests/feat.py      # panneau, carnet, sommet du jour
python3 outils/tests/decorfit.py  # décor stable sur de nombreuses dates
python3 outils/tests/jeu.py       # mini-jeu : ouverture, déplacement, fin, record, Échap, focus
python3 outils/tests/bonus.py     # surprises du paysage : bulles, fumée, étoile filante
python3 outils/tests/bienvenue.py # mot d'accueil : une seule fois, Échap, focus
python3 outils/tests/etirements.py # les 11 exercices en séance, choix du jour, « 1 / 5 », « Ensuite », compteur, aperçu
python3 outils/tests/echo.py      # cri de la vallée : bon mot répété, mal entendu, marmotte, voix seulement avec un son, cadre téléphone
```

Chaque script doit finir par `errors []` (aucune erreur JavaScript). `hero.py`, `figs.py` (planche des pantins : `captures/figs.png` et `figs_nuit.png`) et `echo2.py` produisent surtout des captures à regarder.

**Après toute modification : lancer les tests, regarder quelques captures, puis commit + push sur `main`.** Le site se met à jour tout seul en une ou deux minutes.

## Impression 3D du QR code

`outils/qr/make_qr.py` (plaque simple) et `outils/qr/massif.py` (massif de montagne + pied) génèrent les STL/3MF et vérifient que le code se lit.

```
pip install qrcode trimesh shapely manifold3d mapbox-earcut opencv-python matplotlib numpy
cd outils/qr && python3 massif.py
```

Massif : corps z 0–3 mm, couche blanche 3–3,6 mm, code foncé 3,6–4,6 mm (changements de filament à 3,0 et 3,6 mm).

## Idées en attente

Petits cadeaux imprimés en 3D pour chaque collègue (il faudra la liste des prénoms) : mini-voiture cabossée « À chiffrer », mini-trophées « Champion du… » personnalisés, panneau réversible « Concentration / Porte ouverte ».
