"""Simulation : compare deux stratégies de collecte sur les mêmes bassins."""
import csv
import random

from bassin import PONTON, afficher, creer_dechets, deriver
from robot import Robot
from strategies import STRATEGIES

NB_DECHETS = 25
NB_ESSAIS = 50


def rentrer(robot):
    while robot.position != PONTON:
        robot.avancer(PONTON)


def mission(strategie, graine, montrer=False):
    """Fait une mission complète et renvoie le robot à la fin."""
    random.seed(graine)  # même graine = même bassin de départ
    dechets = creer_dechets(NB_DECHETS)
    robot = Robot()
    if montrer:
        afficher(dechets, robot.position)
    while dechets:
        cible = strategie(robot, dechets)
        if robot.doit_rentrer(cible):
            rentrer(robot)
            robot.vider_et_recharger()
            continue
        robot.avancer(cible)
        robot.ramasser(dechets)
        dechets = deriver(dechets)
    rentrer(robot)
    return robot


def main():
    print("Exemple de bassin (b = bouteille, s = sac, c = canette, P = ponton)")
    mission(STRATEGIES["plus_proche"], graine=0, montrer=True)

    lignes = []
    for nom, strategie in STRATEGIES.items():
        total = 0
        for graine in range(NB_ESSAIS):
            robot = mission(strategie, graine)
            total += robot.distance_totale
            lignes.append([nom, graine, robot.distance_totale, robot.retours, robot.masse])
        print(f"{nom:12} : {total / NB_ESSAIS:.1f} déplacements en moyenne")

    with open("resultats.csv", "w", newline="", encoding="utf-8") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerow(["strategie", "essai", "distance", "retours", "masse_g"])
        ecrivain.writerows(lignes)
    print("Détails enregistrés dans resultats.csv")


if __name__ == "__main__":
    main()
