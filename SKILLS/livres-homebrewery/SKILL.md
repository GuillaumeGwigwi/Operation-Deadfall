---
name: livres-homebrewery
description: Crée, modifie et vérifie les livres Homebrewery V3 d’Operation Deadfall, notamment les aventures D&D 2024, leur cohérence narrative, leur pagination, leurs illustrations et leurs plans. S’applique aussi aux révisions du générateur de livres. Exclut les notes, fiches isolées et outils de jeu.
---

# Livres Homebrewery

Lire les conventions de `AGENTS.md` à la racine du dépôt. Les Cavernes du Chaos servent de **prototype en cours de révision** pour le générateur commun. Distinguer une préférence confirmée par l’utilisateur d’une solution graphique encore à l’essai.

## Choisir le parcours

- **Révision** — Identifier le manuscrit, le générateur, les styles et le public. Vérifier le format avant toute modification. Signaler explicitement tout autre format et conserver celui-ci sauf demande de conversion. Restaurer le moteur indiqué par la source ou la balise `meta[name=generator]`. Demander en cas d’ambiguïté.
- **Création** — Avant le premier rendu, proposer Officiel ou Classique si le choix manque. Si l’utilisateur délègue, prendre Officiel. Partir d’un manuscrit dans `sources/site/` et des composants officiels V3, sans interface de lecture supplémentaire.
- **Générateur** — Reproduire le défaut sur une épreuve. Séparer les règles communes des exceptions propres au livre. Ne généraliser les réglages visuels expérimentaux qu’après validation avec l’utilisateur.

Suivre [les commandes du dépôt](references/commandes.md) pour le parcours retenu. Travailler sur les sources, générer une épreuve à part et conserver le livrable précédent jusqu’au contrôle.

## Composer et relire

Pour écrire ou réviser une aventure, suivre [la relecture narrative](references/narration.md) avant de paginer. Vérifier les conséquences à travers les chapitres et les livres liés.

Lire [la direction artistique](references/composition.md) pour travailler les cartes, le papier, les illustrations ou les tableaux. Placer chaque plan au moment de la décision de jeu. Préserver les repères des salles et les connexions. Garder la texture Homebrewery et choisir la découpe selon la fonction de l’image.

Pour une édition joueurs, sélectionner les sources publiques avant assemblage. Inspecter le contenu embarqué, les noms et les métadonnées. Une variante joueurs dans un livre MJ ne rend jamais le livre partageable.

Contrôler la copie isolée avec le vérificateur, puis relire les captures sur ordinateur et mobile. Tester les interactions présentes. Corriger la cause et reconstruire. Pour la livraison, copier l’HTML contrôlé dans `site/`, l’ouvrir avec `tools/ouvrir-html` et fournir le lien Windows et la taille. Distinguer les limites observées des choix restant à discuter.
