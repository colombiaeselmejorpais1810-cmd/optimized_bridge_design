# main.py: tonight's whole program.
#   1. price the course's Warren bridge
#   2. try Warren, Pratt and Howe shapes at many heights, and keep the cheapest
#   3. improve that shape with simulated annealing
#   4. print the report and a BUILD SHEET to draw in Bridge Designer
# In the Project Studio: choose the "30 min limit", open main.py, press Run.
# On a computer with Python: python main.py   (it runs more annealing steps there)
import sys, time
from site88a import JOINTS
from engine import analyze
from cost import bridge_cost
from sizer import size_with_palette
from search import anneal, legal
from catalogue import name

IN_BROWSER = sys.platform == "emscripten"
STEPS = 150 if IN_BROWSER else 300      # annealing steps (more = slower, a little cheaper)
SEEDS = [1] if IN_BROWSER else [1, 2, 3]   # each seed is a different random search; the cheapest wins

MATERIAL = ["Carbon Steel", "High-Strength Low-Alloy Steel", "Quenched & Tempered Steel"]
SECTION = ["Solid Bar", "Hollow Tube"]


def report(joints, members):
    r = analyze(joints, members)
    c = bridge_cost(joints, members)
    stocks = len({m[2:] for m in members})
    return (f"Status: {r['status']}\n"
            f"Joints {len(joints)}  Members {len(members)}  Stocks {stocks}\n"
            f"Site {c['site']:,.2f}  Steel {c['steel']:,.2f}  Joints {c['joints']:,.2f}  Stocks {c['stocks']:,.2f}\n"
            f"TOTAL ${c['total']:,.2f}")


def warren(h):
    # 9 top joints, half-way between the deck joints, at height h
    J = list(JOINTS) + [(2.0 + 4 * k, h) for k in range(9)]
    P = [(i, i + 1) for i in range(9)]                    # deck
    P += [(12 + k, 13 + k) for k in range(8)]             # top chord
    P += [(k, 12 + k) for k in range(9)]                  # diagonals up
    P += [(12 + k, k + 1) for k in range(9)]              # diagonals down
    return J, P


def pratt(h, howe=False):
    # 8 top joints straight above deck joints 1..8, verticals, diagonals sloping toward the middle
    J = list(JOINTS) + [(4.0 * k, h) for k in range(1, 9)]
    top = lambda k: 11 + k                                # the top joint above deck joint k
    P = [(i, i + 1) for i in range(9)]
    P += [(top(k), top(k + 1)) for k in range(1, 8)]
    P += [(k, top(k)) for k in range(1, 9)]
    P += [(0, top(1)), (9, top(8))]
    for k in range(1, 8):
        if (k < 4.5) != howe:
            P.append((top(k), k + 1))
        else:
            P.append((k, top(k + 1)))
    return J, P


def price_of(J, P):
    M = size_with_palette(J, P)
    if M is None:
        return None, None
    return bridge_cost(J, M)["total"], M


def build_sheet(joints, members):
    print("\nBUILD SHEET (draw it in Bridge Designer in this order, so the numbers match)")
    print("Joints 1 to 12 are already on the site. Add these joints:")
    for j in range(len(JOINTS), len(joints)):
        x, y = joints[j]
        print(f"  joint {j + 1:2d}:  x = {x:6.2f} m   y = {y:6.2f} m")
    print("Members (joints counted from 1, as Bridge Designer does):")
    for i, (a, b, mat, sec, size) in enumerate(members):
        print(f"  member {i + 1:2d}:  joint {a + 1:2d} to joint {b + 1:2d}   {name(mat, sec, size):22s}"
              f"  ({MATERIAL[mat]}, {SECTION[sec]})")
    print("Stocks used:")
    for st in sorted({m[2:] for m in members}):
        n = sum(1 for m in members if m[2:] == st)
        print(f"  {name(*st):22s} x {n}")


if __name__ == "__main__":
    t0 = time.time()

    J, P = warren(4)
    print("1. The course's Warren bridge, 4 m high")
    print(report(J, size_with_palette(J, P)), flush=True)

    print("\n2. Shapes and heights")
    best = None
    tries = [("Warren", h, warren(h)) for h in [2.0 + 0.25 * i for i in range(13)]]
    tries += [("Pratt", h, pratt(h)) for h in [2.5, 3.0, 3.5, 4.0, 4.5, 5.0]]
    tries += [("Howe", h, pratt(h, True)) for h in [2.5, 3.0, 3.5, 4.0, 4.5, 5.0]]
    for shape, h, (J, P) in tries:
        if not legal(J, P):
            continue
        cost, M = price_of(J, P)
        if cost is None:
            print(f"  {shape:6s} {h:4.2f} m: no stock is strong enough")
            continue
        print(f"  {shape:6s} {h:4.2f} m: ${cost:,.2f}", flush=True)
        if best is None or cost < best[0]:
            best = (cost, shape, h, J, P)
    cost, shape, h, J, P = best
    print(f"  cheapest: {shape} at {h} m, ${cost:,.2f}")

    print(f"\n3. Annealing from it: {STEPS} steps per seed (a few minutes per seed)", flush=True)
    M = size_with_palette(J, P)
    start = J
    for seed in SEEDS:
        found = anneal(start, P, STEPS, seed)
        print(f"  seed {seed}: ${found[0]:,.2f}", flush=True)
        if found[0] < cost:
            cost, J, M = found

    print("\n4. The best bridge")
    print(report(J, M))
    build_sheet(J, M)
    print(f"\n({time.time() - t0:.0f} s)")