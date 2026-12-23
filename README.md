# ÉcoBot : simulation d'un robot collecteur de déchets flottants

## Contexte
Avec mon groupe, nous concevons un robot flottant collecteur pour le concours Konkours « Intelligent Boats Macroplastique Challenge ». J'ai voulu simuler en Python sa façon de se déplacer dans un bassin, pour comparer deux stratégies de ramassage en tenant compte de la batterie et de la taille du bac.

## Objectifs
- Représenter un bassin avec des déchets flottants
- Faire ramasser tous les déchets par le robot
- Tenir compte de ses limites (batterie, taille du bac)
- Comparer des stratégies de collecte

## Fonctionnalités réalisées
- Affichage du bassin dans le terminal
- Déplacement vers le déchet le plus proche
- Batterie, capacité du bac et retour au ponton
- Courant qui fait dériver les déchets, 3 types de déchets et masse récupérée
- Comparaison de 2 stratégies sur 50 bassins et export CSV

## Technologies utilisées
- Python 3 (bibliothèque standard uniquement)
- Git et GitHub

## Lancement
```
python src/main.py
```

## Limites
Le modèle est simplifié : grille sans obstacles, courant dans une seule direction, et un déplacement consomme toujours la même énergie.
