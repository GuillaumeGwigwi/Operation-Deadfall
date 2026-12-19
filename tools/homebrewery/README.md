# Choisir le moteur Homebrewery V3

Le choix intervient pendant la génération. Le HTML autonome ne charge aucun moteur à la lecture.

| Option | Version de `marked-hbfm` | Usage |
| --- | --- | --- |
| `--engine official` | 1.0.3 | Nouveaux livres, version de référence de NaturalCrit |
| `--engine classic` | 1.0.1 | Reproduction des éditions historiques du dépôt |

Les deux versions interprètent le Markdown V3. Le mode classique est distinct de l’ancien format « Legacy » de Homebrewery. Le mode officiel reprend le [module importé par Homebrewery 3.24.2](https://github.com/naturalcrit/homebrewery/blob/640c6c7b7a620dbf610ba3073d6d96cf7225963a/client/homebrew/brewRenderer/brewRenderer.jsx#L9) et la [version npm verrouillée](https://github.com/naturalcrit/homebrewery/blob/640c6c7b7a620dbf610ba3073d6d96cf7225963a/package-lock.json). Les deux modes gardent la pagination locale, les styles V3 embarqués et l’assemblage HTML du projet. Les sauts de page et les variables de page de l’éditeur en ligne peuvent donc donner un résultat différent.

## Génération depuis la racine du dépôt

Installer les dépendances JavaScript avec `npm ci --prefix tools/homebrewery`. La pagination demande Python avec Beautiful Soup, Playwright et Chromium installé.

Pour comparer les deux versions sans remplacer le livre courant, utiliser deux destinations distinctes.

```sh
python3 tools/build_livre_cavernes.py --engine official --output site/cavernes-official-mj.html
python3 tools/build_livre_cavernes.py --engine classic --output site/cavernes-classic-mj.html
```

Avec `--engine`, le générateur repart du Markdown et inscrit la version dans la balise HTML `meta name="generator"`. Sans cette option, il reprend les pages du lecteur déjà généré. Sans `--output`, il écrit le livre à son emplacement habituel.

Pour les Cavernes, `--engine official` recompose le livre MJ en 42 pages avec la pagination éditoriale de `tools/cavernes_official.py`. Cette édition utilise FFmpeg pour embarquer les peintures originales en WebP, les styles V3 complétés par `sources/site/livre/cavernes-2024.css` et les 35 cartes de Marc Moureau dans `sources/site/livre/plans/`. Les fichiers reprennent les noms des cartes 1.01 à 1.12 référencées dans `sources/raw/chaos-caves/chaos-caves.html` sous `https://5e.tools/img/adventure/HotB/`. Le plan original de Pont-des-Aulnes complète cet ensemble avec les vues MJ, Raid et Joueurs. Après modification du manuscrit, contrôler les limites des pages et les liens des salles dans Chromium. Le mode sans option reprend toujours l’ancien lecteur et ne contient pas les plans.

Les scripts `render_*.mjs` acceptent aussi `--engine`, puis à défaut la variable `HOMEBREWERY_ENGINE`, puis `classic` pour préserver les commandes existantes. Pour un nouveau générateur, importer `hbfm` et `renderer` depuis `./engine.mjs`. Exécuter chaque version dans un processus distinct pour isoler les extensions de Marked.

Pour vérifier les deux modes sans modifier les livrables, lancer `node --test tests/homebrewery-engines.test.mjs`.
