# ÉcoBot : simulation d'un robot collecteur de déchets flottants

## Contexte
En groupe, nous concevons un robot aquatique collecteur pour le concours Konkours « Intelligent Boats Macroplastique Challenge ». Ce projet simule sa navigation dans un bassin avant de passer au réel.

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
python main.py
```

## Limites
Le modèle est simplifié : grille sans obstacles, courant dans une seule direction, et un déplacement consomme toujours la même énergie.
