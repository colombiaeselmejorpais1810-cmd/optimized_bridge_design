# engine.py: Santiago's Session 3 engine (member_k, gauss_jordan, solve_truss), adapted:
# members now carry a stock, the supports come from site88a, K is inverted ONCE
# and used for all 10 load cases, and every member is checked against its strength.
import math
from catalogue import area, E, tension_strength, compression_strength
from site88a import FIXED_X, FIXED_Y
from loads import load_cases


def member_k(x1, y1, x2, y2, EA):
    dx = x2 - x1
    dy = y2 - y1
    l = math.hypot(dx, dy)
    c = dx / l
    s = dy / l
    k_axial = EA / l
    k = [
        [c * c, c * s, -c * c, -c * s],
        [c * s, s * s, -c * s, -s * s],
        [-c * c, -c * s, c * c, c * s],
        [-c * s, -s * s, c * s, s * s]
    ]
    for i in range(4):
        for j in range(4):
            k[i][j] *= k_axial
    return k


def stiffness(joints, members):
    n = 2 * len(joints)
    K = [[0.0] * n for _ in range(n)]
    for a, b, mat, sec, size in members:
        x1, y1 = joints[a]
        x2, y2 = joints[b]
        k = member_k(x1, y1, x2, y2, E * area(sec, size))
        slots = [2 * a, 2 * a + 1, 2 * b, 2 * b + 1]
        for r in range(4):
            for c in range(4):
                K[slots[r]][slots[c]] += k[r][c]
    held = [2 * j for j in FIXED_X] + [2 * j + 1 for j in FIXED_Y]
    for h in held:                        # a held direction: zero row and column, 1 on the diagonal
        for i in range(n):
            K[h][i] = 0.0
            K[i][h] = 0.0
        K[h][h] = 1.0
    return K


def invert(K):
    # Santiago's gauss_jordan, run on [K | I] so it gives K's inverse. No row swaps; None below 0.99.
    n = len(K)
    A = []
    for i in range(n):
        A.append(K[i][:] + [1.0 if j == i else 0.0 for j in range(n)])
    for i in range(n):
        pivot = A[i][i]
        if abs(pivot) < 0.99:
            return None
        for j in range(i, 2 * n):
            A[i][j] /= pivot
        for r in range(n):
            factor = A[r][i]
            if r != i and factor != 0.0:  # skipping zeros makes it much faster
                Ar, Ai = A[r], A[i]
                for j in range(i, 2 * n):
                    Ar[j] -= factor * Ai[j]
    return [row[n:] for row in A]


def analyze(joints, members):
    Kinv = invert(stiffness(joints, members))
    if Kinv is None:
        return {"status": "UNSTABLE"}
    forces = []
    for f in load_cases(joints, members):
        u = [sum(row[j] * f[j] for j in range(len(f))) for row in Kinv]
        row = []
        for a, b, mat, sec, size in members:
            dx = joints[b][0] - joints[a][0]
            dy = joints[b][1] - joints[a][1]
            L = math.hypot(dx, dy)
            stretch = (dx * (u[2 * b] - u[2 * a]) + dy * (u[2 * b + 1] - u[2 * a + 1])) / L
            row.append(E * area(sec, size) / L * stretch)
        forces.append(row)
    status = "PASSES"
    for i, (a, b, mat, sec, size) in enumerate(members):
        L = math.dist(joints[a], joints[b])
        pull = max(0.0, max(case[i] for case in forces))
        push = max(0.0, -min(case[i] for case in forces))
        if pull > tension_strength(mat, sec, size) or push > compression_strength(mat, sec, size, L):
            status = "FAILS"
    return {"status": status, "forces": forces}
