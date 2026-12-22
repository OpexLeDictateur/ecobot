"""Le robot collecteur."""
from bassin import PONTON


def distance(a, b):
    """Distance en nombre de déplacements (pas de diagonale)."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


class Robot:
    def __init__(self):
        self.position = PONTON
        self.distance_totale = 0
        self.collectes = 0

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

    def ramasser(self, dechets):
        if self.position in dechets:
            dechets.remove(self.position)
            self.collectes += 1
