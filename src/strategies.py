"""Deux façons de choisir le prochain déchet."""


def plus_proche(robot, dechets):
    return robot.plus_proche(dechets)


def balayage(robot, dechets):
    """Parcourt le bassin colonne par colonne, en zigzag."""
    return min(dechets, key=lambda d: (d[0], d[1] if d[0] % 2 == 0 else -d[1]))


STRATEGIES = {"plus_proche": plus_proche, "balayage": balayage}
