"""Le robot collecteur."""
from bassin import PONTON
from bassin import TYPES

BATTERIE_MAX = 100  # 1 unité = 1 déplacement
CAPACITE_BAC = 6


def distance(a, b):
    """Distance en nombre de déplacements (pas de diagonale)."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


class Robot:
    def __init__(self):
        self.position = PONTON
        self.distance_totale = 0
        self.collectes = 0
        self.batterie = BATTERIE_MAX
        self.bac = 0
        self.retours = 0
        self.masse = 0

    def plus_proche(self, dechets):
        return min(dechets, key=lambda d: (distance(self.position, d), d))

    def avancer(self, cible):
        """Avance d'une case vers la cible."""
        x, y = self.position
        if x != cible[0]:
            x += 1 if cible[0] > x else -1
        elif y != cible[1]:
            y += 1 if cible[1] > y else -1
        else:
            return
        self.position = (x, y)
        self.distance_totale += 1
        self.batterie -= 1

    def doit_rentrer(self, cible):
        """Vrai si le bac est plein ou si la batterie ne permet pas l'aller-retour."""
        besoin = distance(self.position, cible) + distance(cible, PONTON)
        return self.bac >= CAPACITE_BAC or self.batterie < besoin + 2

    def vider_et_recharger(self):
        self.bac = 0
        self.batterie = BATTERIE_MAX
        self.retours += 1

    def ramasser(self, dechets):
        if self.position in dechets:
            type_dechet = dechets.pop(self.position)
            self.masse += TYPES[type_dechet][1]
            self.collectes += 1
            self.bac += 1
