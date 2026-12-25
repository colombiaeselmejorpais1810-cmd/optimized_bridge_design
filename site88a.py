# site88a.py: the facts about site 88A (from the Session 1 and 2 slides and the Handbook).

# The 12 given joints: 10 deck joints every 4 m, then the two anchorages.
JOINTS = [(4.0 * i, 0.0) for i in range(10)] + [(-8.0, 0.0), (44.0, 0.0)]

FIXED_X = {4, 10, 11}         # held left-right: the pier and the anchorages
FIXED_Y = {0, 4, 9, 10, 11}   # held up-down: both abutments, the pier, the anchorages

SITE_COST = 38100 + 8500 + 32700 + 42300 + 12000      # = 133,600
DECK_LOAD = 1.35 * 120.265 + 33.097                   # kN on each inner deck joint
AXLES = (71, 181)                                     # front, rear axle, kN
TRUCK_FACTOR = 1.75 * 1.33                            # load factor x impact


def joint_ok(x, y):
    # on the 0.25 m grid?
    if abs(x * 4 - round(x * 4)) > 1e-9 or abs(y * 4 - round(y * 4)) > 1e-9:
        return False
    if y < -16 or y > 16:
        return False
    left, right = 0.0, 36.0
    if y <= 0.125:                       # at or below the deck: the banks slope
        dy = 8.8 - y
        left = max(1.0, -4.0 + 0.5 * dy - 0.5)
        right = min(35.0, 40.0 - 0.5 * dy + 0.5)
        if 15.0 < x < 17.0:              # within 1 m of the pier
            return False
    return left - 1e-9 <= x <= right + 1e-9


def member_hits_pier(A, B):
    # does the member from A to B pass under the top of the pier (x = 16)?
    if A[0] == B[0]:
        return False
    if (A[0] < 16 and B[0] < 16) or (A[0] > 16 and B[0] > 16):
        return False
    y = A[1] + (B[1] - A[1]) / (B[0] - A[0]) * (16 - A[0])
    return y < -0.01