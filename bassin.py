"""Le bassin du port : une grille avec des déchets flottants."""
import random

LARGEUR = 20
HAUTEUR = 10
PONTON = (0, 0)  # point de départ du robot


def creer_dechets(nombre):
    """Place des déchets au hasard (jamais sur le ponton)."""
    cases = [(x, y) for x in range(LARGEUR) for y in range(HAUTEUR) if (x, y) != PONTON]
    return set(random.sample(cases, nombre))


def afficher(dechets, robot):
    for y in range(HAUTEUR):
        ligne = ""
        for x in range(LARGEUR):
            if (x, y) == robot:
                ligne += "R"
            elif (x, y) in dechets:
                ligne += "*"
            elif (x, y) == PONTON:
                ligne += "P"
            else:
                ligne += "."
        print(ligne)
    print()
