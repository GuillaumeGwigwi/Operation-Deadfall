# La Réserve de Yelena — préparation MJ

Le [fichier de boutique](reserve-yelena-voss.json) contient le portrait de Yelena Voss, son dé de négociation, les secrets du MJ et le stock initial. Garder ce fichier côté MJ. Les joueurs reçoivent uniquement les objets remis.

## Mise en place

1. Utiliser une version de La Guilde intégrant les consommables temporaires. Une ancienne version peut accepter le fichier en ignorant ses effets. Vérifier la présence de **Effet en buvant** pour une potion vierge dans la Forge d’objets.
2. Dans **Bibliothèque → Boutiques → Importer**, choisir le JSON et contrôler les sept articles. Réimporter crée une copie avec son propre stock.
3. Pour chaque remise, choisir **Donner**, le personnage et la quantité. Laisser **Faire payer le personnage** coché pour une vente au prix affiché. Décocher pour le cadeau ou une avance. La déduction automatique du stock est activée.
4. Le joueur ouvre **Consommables** dans **Table** ou **En partie**. Les potions de soins de la Forge conservent leur commande de soins habituelle.
5. Hors combat, le MJ avance le temps de jeu dans **Réglages → Exploration (min) → Avancer les effets**. Le temps passé à discuter autour de la table ne compte pas.

## Catalogue du 12 Mirtul

| Article | Prix unitaire | Stock | Effet |
|---|---:|---:|---|
| Potion de soins | 50 po | 6 | 2d4 + 2 PV |
| Potion de soins supérieurs | 150 po | 2 | 4d4 + 4 PV |
| Antidote | 25 po | 3 | Avantage aux sauvegardes contre le poison pendant 1 h |
| Potion d’escalade | 50 po | 2 | Vitesse d’escalade égale à la marche pendant 1 h |
| Potion de vision nocturne | 50 po | 3 | Vision dans le noir à 18 m pendant 8 h |
| Potion de résistance au feu | 100 po | 1 | Résistance au feu pendant 1 h |
| Potion de pas feutrés | 45 po | 2 | Avantage en Discrétion pendant 10 min |

Les deux soins utilisent les modèles de la Forge. Les cinq autres fiches portent les effets retenus pour cette campagne. **Pas feutrés** est la spécialité de Yelena.

Le cadeau unique au groupe vient des six potions de soins. Lors d’une négociation, lancer le dé de Yelena depuis sa fiche. Le MJ applique les remises et tient le compte des avances sur les 300 po promises pour Vinx. La table ne déduit pas automatiquement cette dette de la récompense.

## Contrôle avant la séance

Sur une table d’essai, vendre une fiole de Pas feutrés à un PJ qui possède 50 po. Il doit rester 5 po et une fiole chez Yelena. Après consommation, vérifier l’avantage en Discrétion, puis son expiration après dix minutes. Le parcours automatisé de La Guilde accepte le chemin de ce JSON en argument de `tests/e2e_consommables.py`.
