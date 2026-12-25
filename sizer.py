# sizer.py: Santiago's cheapest() from the s4-size lab (fixed: everything in kN, and the right prices),
# then a whole-bridge sizer and the palette step.
import math
from catalogue import all_stocks, tension_strength, compression_strength, cost_per_metre
from engine import analyze


def cheapest(pull, push, L, allowed):
    # the cheapest stock in `allowed` that holds `pull` kN in tension and `push` kN in compression
    best = None
    best_cost = None
    for stock in allowed:
        mat, sec, size = stock
        if tension_strength(mat, sec, size) < pull:
            continue
        if compression_strength(mat, sec, size, L) < push:
            continue
        cost = cost_per_metre(mat, sec, size) * L
        if best is None or cost < best_cost:
            best = stock
            best_cost = cost
    return best


def size(joints, pairs, allowed=None, rounds=8):
    if allowed is None:
        allowed = all_stocks()
    members = [(a, b, 0, 1, 12) for a, b in pairs]      # start: every member a CS 100 tube
    for _ in range(rounds):
        result = analyze(joints, members)
        if result["status"] == "UNSTABLE":
            return None
        forces = result["forces"]
        new = []
        for i, (a, b, *_) in enumerate(members):
            L = math.dist(joints[a], joints[b])
            pull = max(0.0, max(case[i] for case in forces))
            push = max(0.0, -min(case[i] for case in forces))
            stock = cheapest(pull, push, L, allowed)
            if stock is None:
                return None
            new.append((a, b) + stock)
        if new == members:                                # nothing changed: done
            break
        members = new                                     # heavier stocks change the self-weight: go again
    if analyze(joints, members)["status"] != "PASSES":
        return None
    return members


def total(joints, members):
    from cost import bridge_cost
    return bridge_cost(joints, members)["total"]


def size_with_palette(joints, pairs):
    # size every member, then drop one stock at a time while that makes the bridge cheaper ($1,000 per stock)
    best = size(joints, pairs)
    if best is None:
        return None
    best_cost = total(joints, best)
    improved = True
    while improved:
        improved = False
        used = sorted({m[2:] for m in best})
        for stock in used:
            others = [s for s in used if s != stock]
            trial = size(joints, pairs, others)
            if trial is not None and total(joints, trial) < best_cost - 1e-6:
                best = trial
                best_cost = total(joints, trial)
                improved = True
                break
    return best

