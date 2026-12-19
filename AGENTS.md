# Conventions du projet Operation Deadfall

## Livres — format Homebrewery

Pour créer ou réviser un livre, lire [le skill livres-homebrewery](SKILLS/livres-homebrewery/SKILL.md). Les Cavernes du Chaos sont le prototype du générateur commun en cours de développement. Ses réglages graphiques restent à affiner avec l’utilisateur.

Cette règle s’applique uniquement aux **livres**. Un livre est un document que l’utilisateur désigne comme tel ou qui est conçu comme un ouvrage à lire ou à consulter, organisé en pages ou en chapitres. Se fonder sur l’usage prévu, quel que soit le nom du fichier ou son extension. Les notes de travail, fiches isolées, outils interactifs et sites qui ne sont pas des livres sont hors périmètre.

Pour tout nouveau livre, utiliser exclusivement les éléments de mise en page et les styles officiels de Homebrewery. Présenter directement les pages du livre, sans interface de lecture ajoutée autour. Conserver ce format lors des mises à jour.

Pour chaque nouveau livre, laisser l’utilisateur choisir le moteur de génération avant le premier rendu, sauf s’il a déjà exprimé son choix. Proposer **Officiel** (`--engine official`, version du moteur Markdown utilisée par NaturalCrit pour Homebrewery 3.24.2) ou **Classique** (`--engine classic`, version historique du dépôt). Les deux modes utilisent les styles Homebrewery V3 et la pagination du projet. Si l’utilisateur délègue le choix, privilégier Officiel pour un nouveau livre. Pour une mise à jour, conserver le moteur identifié dans les sources ou les métadonnées, sauf demande contraire. En cas de doute, demander lequel utiliser. Ne pas ajouter de sélecteur au livre livré. Voir [le guide de génération](tools/homebrewery/README.md).

Avant de modifier un livre existant, vérifier son format. S’il n’est pas au format Homebrewery, le signaler explicitement à l’utilisateur avant toute modification et préciser le format constaté. Ne pas le convertir automatiquement.

## Sites à partager

Tous les sites demandés pour ce projet doivent être livrés en fichiers HTML autonomes dans `site/`.
Chaque HTML livré doit embarquer son CSS, son JavaScript, ses données, ses images et, si nécessaire, ses polices. Il doit rester utilisable après copie du seul fichier dans un dossier vide, sans serveur, installation ni connexion Internet. Aucun CDN, fichier voisin, import JavaScript, feuille CSS externe ou image externe ne peut être nécessaire à son fonctionnement.
Les sources d’édition peuvent être séparées, mais elles restent dans `sources/site/`, et les outils de génération dans `tools/`. Ne pas présenter un ensemble HTML + JS + CSS + assets comme le livrable final.
Vérifier dans un navigateur une copie isolée du HTML : images, interactions, mobile et absence de requêtes vers des fichiers voisins ou Internet. Signaler la taille du fichier si les images rendent le partage volumineux.

Quand tu présentes un HTML du projet à l’utilisateur, ouvre-le directement avec `tools/ouvrir-html site/nom-du-fichier.html`, sauf demande contraire. Donner aussi le lien `file://` Windows renvoyé par la commande pour pouvoir le rouvrir depuis le navigateur.

## Public joueurs

« Pour les joueurs » signifie sans spoilers, y compris dans les données, images, noms de fichiers, métadonnées et code embarqués. Ne pas embarquer les sources MJ, même masquées dans l’interface. Une exception de divulgation validée par le MJ doit rester limitée à son périmètre et être consignée dans les notes de campagne, hors du livrable.

## Illustrations et rédaction

Utiliser d’abord les assets récupérés du projet, puis chercher sur le web si aucun asset pertinent ne convient. Créer une image seulement en dernier recours. Vérifier la confidentialité et la pertinence d’une image avant de l’embarquer ; ne pas présenter une illustration générique comme un portrait identifié. Embarquer les images dans le HTML sans métadonnées superflues.
Supprimer les phrases de remplissage et les répétitions éditoriales ; conserver les faits utiles et les libellés nécessaires aux interactions.
