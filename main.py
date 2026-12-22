from bassin import PONTON, afficher, creer_dechets, deriver
from robot import Robot

dechets = creer_dechets(25)
robot = Robot()
afficher(dechets, robot.position)

while dechets:
    cible = robot.plus_proche(dechets)
    if robot.doit_rentrer(cible):
        while robot.position != PONTON:
            robot.avancer(PONTON)
        robot.vider_et_recharger()
        continue
    robot.avancer(cible)
    robot.ramasser(dechets)
    dechets = deriver(dechets)

while robot.position != PONTON:
    robot.avancer(PONTON)

print(f"{robot.collectes} déchets ramassés en {robot.distance_totale} déplacements")
print(f"Retours au ponton en cours de mission : {robot.retours}")
print(f"Masse totale récupérée : {robot.masse} g")
