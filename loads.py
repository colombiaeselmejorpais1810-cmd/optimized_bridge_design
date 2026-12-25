# loads.py: the 10 load cases
# loads.py: the 10 load cases. A member is (a, b, mat, sec, size): joint a to joint b, and its stock.
import math
from catalogue import area, DENSITY
from site88a import DECK_LOAD, AXLES, TRUCK_FACTOR, FIXED_X, FIXED_Y


def self_weight(joints, members):
    # kN pulling down at EACH end of each member (half of one truss's member, factored by 1.35)
    out = []
    for a, b, mat, sec, size in members:
        L = math.dist(joints[a], joints[b])
        out.append(1.35 * area(sec, size) * L * DENSITY * 9.8066 / 2000)
    return out


def load_cases(joints, members):
    n = 2 * len(joints)
    weights = self_weight(joints, members)
    base = [0.0] * n                      # slot 2j = joint j left-right, slot 2j+1 = joint j up-down
    for i in range(len(members)):
        a, b = members[i][0], members[i][1]
        base[2 * a + 1] -= weights[i]
        base[2 * b + 1] -= weights[i]
    for j in range(10):                   # the deck: half a load on the two end joints
        if j == 0 or j == 9:
            base[2 * j + 1] -= DECK_LOAD / 2
        else:
            base[2 * j + 1] -= DECK_LOAD
    cases = []
    for c in range(10):
        f = base[:]
        if c >= 1:                        # truck: front axle on deck joint c, rear on c - 1
            f[2 * c + 1] -= TRUCK_FACTOR * AXLES[0]
            f[2 * (c - 1) + 1] -= TRUCK_FACTOR * AXLES[1]
        for j in FIXED_X:
            f[2 * j] = 0.0
        for j in FIXED_Y:
            f[2 * j + 1] = 0.0
        cases.append(f)
    return cases

