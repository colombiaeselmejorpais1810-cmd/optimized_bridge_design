# search.py: simulated annealing (Session 4) on the shape: move one added joint a little,
# re-size the whole bridge, and keep the move with the acceptance rule.
import math, random
from site88a import JOINTS, joint_ok, member_hits_pier
from sizer import size_with_palette, total

NFIXED = len(JOINTS)


def legal(joints, pairs):
    if len(joints) > 50 or len(pairs) > 120 or len(set(joints)) != len(joints):
        return False
    if list(joints[:NFIXED]) != JOINTS:
        return False
    for x, y in joints[NFIXED:]:
        if not joint_ok(x, y):
            return False
    seen = set()
    count = [0] * len(joints)
    for a, b in pairs:
        key = (min(a, b), max(a, b))
        if a == b or key in seen:
            return False
        seen.add(key)
        A, B = joints[a], joints[b]
        if member_hits_pier(A, B):
            return False
        for j, Q in enumerate(joints):          # no member may pass through another joint
            if j == a or j == b:
                continue
            cross = (B[0] - A[0]) * (Q[1] - A[1]) - (B[1] - A[1]) * (Q[0] - A[0])
            if abs(cross) < 1e-9 and min(A[0], B[0]) <= Q[0] <= max(A[0], B[0]) and min(A[1], B[1]) <= Q[1] <= max(A[1], B[1]):
                return False
        count[a] += 1
        count[b] += 1
    for c in count[NFIXED:]:                     # every added joint needs at least 2 members
        if c < 2:
            return False
    return True


def neighbor(joints, pairs, rng):
    # move one added joint by a quarter-metre step or two; try again until the shape is legal
    free = list(range(NFIXED, len(joints)))
    for _ in range(100):
        j = rng.choice(free)
        x, y = joints[j]
        nx = x + 0.25 * rng.choice([-2, -1, 1, 2])
        ny = y + 0.25 * rng.choice([-2, -1, 0, 1, 2])
        new = joints[:j] + [(nx, ny)] + joints[j + 1:]
        if legal(new, pairs):
            return new, pairs
    return joints, pairs


def price(joints, pairs):
    members = size_with_palette(joints, pairs)
    if members is None:
        return math.inf, None
    return total(joints, members), members


def accept_probability(delta, T):
    if delta <= 0:
        return 1.0
    return math.exp(-delta / T)


def anneal(joints, pairs, steps, seed, T0=2000.0, T1=20.0):
    rng = random.Random(seed)
    cur_cost, cur_members = price(joints, pairs)
    best = (cur_cost, joints, cur_members)
    for k in range(steps):
        T = T0 * (T1 / T0) ** (k / max(1, steps - 1))     # cool from T0 down to T1
        new_joints, new_pairs = neighbor(joints, pairs, rng)
        cost, members = price(new_joints, new_pairs)
        if rng.random() < accept_probability(cost - cur_cost, T):
            joints, pairs, cur_cost = new_joints, new_pairs, cost
            if cost < best[0]:
                best = (cost, new_joints, members)
    return best
