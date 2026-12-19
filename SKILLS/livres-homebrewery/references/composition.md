# Composition des aventures D&D 2024

La référence de travail est le livre MJ des Cavernes. Ses 42 pages et ses réglages de cadrage dépendent de ce manuscrit. Évaluer chaque évolution sur une page de texte, une rencontre illustrée et une carte. Revoir aussi la page suivante dès qu’un bloc change de place.

## 1. Le plan au moment de la décision

Un MJ a besoin du plan avant de décrire les issues, de placer les protagonistes ou de juger les renforts. Un atlas final impose deux changements de contexte à chaque consultation. Commencer par une vue générale au choix de l’itinéraire. Placer ensuite le plan local sur l’ouverture du lieu ou immédiatement avant sa première salle. Pour une rencontre isolée, rapprocher la carte de la mise en place. Ne pas répéter le plan entier pour chaque salle d’un même complexe.

Dans les Cavernes, la vue du ravin sert aussi d’index. Chaque plan A à K ouvre la description du repaire. Le tableau sous la carte relie codes, noms et pages. Chaque titre de salle renvoie au plan. Vérifier les passages D5–E3, D4–F2, G6–K5 et H5–I3 dans les deux sens. La nothic et l’ours-hibou ont leur introduction sur la page du plan pour libérer les colonnes de jeu.

Préserver le rapport largeur/hauteur, la grille, l’échelle et les légendes. Une carte verticale appelle une légende latérale. Garder la résolution originale au zoom. Dans les Cavernes, contrôler 12 plans MJ, 12 plans joueurs et 11 plans sans pions. Ajouter les trois variantes de Pont-des-Aulnes en page 5 avant le lavoir. Vérifier les huit renvois et l’ouverture de la vue Raid depuis les pages 12 et 42. Le ravin ne possède que deux variantes. Tester l’image téléchargée séparément avant partage.

## 2. Le support sous le texte

Le thème V3 5ePHB embarque un papier en image et une couleur de secours `#EEE5CE`. Viser un blanc cassé légèrement chaud, avec un grain visible dans les marges. Éviter la dominante jaune, les fonds orange proches du papier et les lignes de tableau transparentes qui laissent traverser les taches de texture.

Palette validée pour les Cavernes dans `sources/site/livre/cavernes-2024.css` — fusion `luminosity` sur `#f7f5f0` et blanc à 48 % derrière le contenu. Garder les couleurs des illustrations, de la couverture et des plans intactes. Comparer les tableaux (p. 3), le passage à lire (p. 6) et l’index du ravin (p. 10) sur ordinateur et mobile. Les fonds gris bleuté et les titres bordeaux servent de référence pour les prochaines épreuves.

Le papier Homebrewery est une préférence du projet. Les photos du livre imprimé sous éclairage coloré ne permettent pas d’en déduire une couleur de papier exacte.

## 3. La transition entre image et texte

Les deux photos de référence montrent des usages différents. Dans [les historiques](https://cdn.mos.cms.futurecdn.net/C5ERz8APbfkjyCQ5o9EQLX.jpg), les paysages forment des bandes qui organisent la page. Dans [les pages du paladin](https://cdn.mos.cms.futurecdn.net/FLtkmpU3r7DzS4yvkdz7aL.jpg), des cadres verticaux structurent les figures et certains éléments dépassent du cadre. Ces vues ne révèlent ni les fichiers de travail ni les filtres de production. Examiner les copies locales dans `sources/propositions/politique-thay-mj/recherche-style/`.

| Fonction | Traitement à essayer | Contrôle visuel |
| --- | --- | --- |
| Couverture ou scène pleine page | Bord franc jusqu’au papier coupé. Si le titre se perd, assombrir localement sa zone. | Silhouette et titre lisibles en miniature. |
| Paysage en tête de page | Laisser les trois côtés extérieurs pleins. Employer une coupe franche pour une bande structurée ou un masque V3 `imageMaskEdge` côté texte pour une transition peinte. | L’horizon et les indices restent intacts. Le grain réapparaît avant la première ligne. |
| Portrait dans un angle | Garder les côtés au contact du bord. Dégager l’épaule vers la colonne et fondre la base. Pour une image déjà détourée, inspecter d’abord sa transparence. | Contrôler les yeux, les mains et les accessoires. Éviter la double auréole et les angles rectangulaires résiduels. |
| Figure isolée ou vignette centrale | Essayer `imageMaskCenter` ou un détourage existant. Préférer un cadre si l’environnement est indispensable. | Le sujet reste identifiable sans agrandir la page. |
| Carte, inscription ou document à lire | Conserver les bords, les couleurs et tous les signes utiles. | Tester une légende fine et les quatre coins au zoom. |

Dans les Cavernes, les originaux PNG portent déjà des bords peints. Les WebP historiques y ajoutaient un fondu sur quatre côtés. Repartir du PNG, ajuster la zone visible puis choisir le masque. Une correction de cadrage précède tout filtre. Éviter le sépia global, le flou uniforme et les ombres portées systématiques. Les essais de bordure de ce livre restent dans sa feuille de styles. Pour les nouveaux livres, utiliser les composants V3 officiels.

## 4. Rythme des pages

Examiner les doubles pages puis chaque colonne à taille réelle. Garder un titre avec son premier paragraphe, un tableau avec son en-tête et une consigne de jeu avec son déclencheur. Réserver la pleine largeur aux tableaux dont les cellules deviennent difficiles à parcourir sur une seule colonne. Sur petit écran, contrôler la lecture sans défilement latéral et l’ordre image, titre, texte. Si le texte déborde, déplacer d’abord une unité de sens avant de réduire le corps typographique.

### Lettrines en deux colonnes

Contrôler le premier mot entier sous chaque titre de chapitre. Le thème V3 peut déplacer une lettrine flottante dans la colonne suivante tout en laissant le reste du mot sous le titre. Le vérificateur signale les paragraphes à lettrine fragmentés après un `h1`. Une page sans débordement peut encore présenter ce défaut.

Garder l’introduction courte et solidaire avec `break-inside: avoid-column` et contenir le flottant avec `display: flow-root`. Pour une composition avec portrait, tester un départ de l’encadré dans la seconde colonne. Limiter les sauts de colonne à l’impression et aux écrans à deux colonnes. Vérifier la page suivante, les guillemets isolés, l’ordre sur mobile et la position des lettrines sur les captures.
