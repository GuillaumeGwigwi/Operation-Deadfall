# Conduire une épreuve depuis la racine du dépôt

Le dépôt utilise Node, uv et Chromium. Si les modules Node manquent, exécuter `npm ci --prefix tools/homebrewery`. Si Chromium manque, exécuter `uv run --with playwright==1.58.0 playwright install chromium`. Les Cavernes utilisent aussi FFmpeg.

Pour une révision, relever le moteur dans le début du livre et rechercher le générateur avec le nom du livrable.

```bash
head -c 700 site/livre-cavernes-du-chaos-mj.html
node --test tests/homebrewery-engines.test.mjs
```

La version 1.0.3 de marked-hbfm correspond à Officiel, la version 1.0.1 à Classique. Les styles V3 et la pagination locale sont distincts du moteur Markdown.

## Nouveau manuscrit ou livre déjà produit par le générateur commun

Utiliser une ligne isolée `\page` pour séparer les pages et `\column` pour forcer la colonne suivante sur papier. Le générateur laisse la pagination à l’auteur. Conserver les images PNG, JPEG ou WebP sous le dossier du manuscrit, avec un chemin relatif dans `img src`. Les fichiers CSS ou scripts locaux supplémentaires, les images de fond personnalisées et les variantes interactives nécessitent un assemblage dédié. Les composants de départ se trouvent dans `sources/homebrewery/templates/`.

Adapter les chemins et le moteur au choix exprimé. Le premier titre de la première page donne le titre HTML. Les pages possèdent des ancres `#p1`, `#p2`, etc.

```bash
uv run --with beautifulsoup4 python -B tools/build_homebrewery.py sources/site/mon-livre/livre.md --engine official --output /tmp/epreuve.html
```

## Les Cavernes du Chaos, livre MJ

Le manuscrit historique se trouve dans `sources/propositions/preludes-thay/01-les-cavernes-du-chaos.homebrewery.md`. Utiliser cette commande pour conserver les plans et la composition en cours.

```bash
uv run --with beautifulsoup4 --with playwright==1.58.0 python -B tools/build_livre_cavernes.py --engine official --output /tmp/epreuve.html
```

Omettre le moteur reprend l’ancien lecteur sans cartes. Le mode classique reprend le flux historique. Le livre d’Alaor a son propre parcours via `--prelude alaor`.

Pour actualiser Pont-des-Aulnes après modification de `sources/site/pont-des-aulnes/plan.html` ou de son illustration, exécuter `uv run --with playwright==1.58.0 python -B tools/build_pont_des_aulnes.py --export` avant la composition du livre. Ce script régénère le site du plan, les exports PNG et les deux variantes WebP annotées. Le livre utilise directement le PNG vierge pour les joueurs. Contrôler les indices des lieux dans `village()` et les destinations des pieds de page.

Après ajout, suppression ou déplacement de blocs, vérifier les bornes de `PAGES`, les indices de `SCENES`, `PORTRAITS` et `STARTS` dans `tools/cavernes_official.py`. Vérifier les sélecteurs `data-start` de `sources/site/livre/cavernes-2024.css`. Le nombre de blocs et la place des illustrations ne suffisent pas à prouver que les bonnes salles suivent les bons plans.

## Vérification commune

```bash
uv run --with playwright==1.58.0 python -B tools/verify_homebrewery.py /tmp/epreuve.html --captures /tmp/relecture-livre
```

Le contrôle copie le fichier seul, bloque les requêtes secondaires, relève les images non chargées, les ancres défectueuses et les débordements de texte ou de tableaux. Il teste les styles écran à 1 200, 390 et 320 pixels et les styles d’impression. Inspecter les captures pour les chevauchements, les pages creuses, les coupes, les masques et les secrets MJ. Tester séparément les clics et l’impression PDF si elle est demandée.

Après validation, adapter le nom de destination à l’ouvrage.

```bash
cp /tmp/epreuve.html site/mon-livre.html
tools/ouvrir-html site/mon-livre.html
```
