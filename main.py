from bassin import afficher, creer_dechets
from robot import Robot

dechets = creer_dechets(15)
robot = Robot()
afficher(dechets, robot.position)

while dechets:
    cible = robot.plus_proche(dechets)
    robot.avancer(cible)
    robot.ramasser(dechets)

print(f"{robot.collectes} déchets ramassés en {robot.distance_totale} déplacements")
