"""Le bassin du port : une grille avec des déchets flottants."""
import random

LARGEUR = 20
HAUTEUR = 10
PONTON = (0, 0)  # point de départ du robot

# symbole -> (nom, masse en grammes)
TYPES = {"b": ("bouteille", 30), "s": ("sac", 8), "c": ("canette", 15)}


def creer_dechets(nombre):
    """Place des déchets au hasard (jamais sur le ponton)."""
    cases = [(x, y) for x in range(LARGEUR) for y in range(HAUTEUR) if (x, y) != PONTON]
    positions = random.sample(cases, nombre)
    return {p: random.choice(list(TYPES)) for p in positions}


def deriver(dechets, proba=0.1):
    """Le courant pousse parfois un déchet d'une case vers la droite."""
    nouveaux = {}
    for (x, y), t in dechets.items():
        cible = (x + 1, y)
        libre = x + 1 < LARGEUR and cible not in dechets and cible not in nouveaux
        if libre and random.random() < proba:
            nouveaux[cible] = t
        else:
            nouveaux[(x, y)] = t
    return nouveaux


def afficher(dechets, robot):
    for y in range(HAUTEUR):
        ligne = ""
        for x in range(LARGEUR):
            if (x, y) == robot:
                ligne += "R"
            elif (x, y) in dechets:
                ligne += dechets[(x, y)]
            elif (x, y) == PONTON:
                ligne += "P"
            else:
                ligne += "."
        print(ligne)
    print()
