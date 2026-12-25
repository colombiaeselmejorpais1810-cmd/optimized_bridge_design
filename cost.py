# cost.py: the price of a bridge, the way Bridge Designer counts it.
import math
from catalogue import cost_per_metre
from site88a import SITE_COST


def bridge_cost(joints, members):
    steel = 0.0
    for a, b, mat, sec, size in members:
        steel += math.dist(joints[a], joints[b]) * cost_per_metre(mat, sec, size)
    stocks = set()
    for a, b, mat, sec, size in members:
        stocks.add((mat, sec, size))
    parts = {"site": SITE_COST, "steel": steel, "joints": 800 * len(joints), "stocks": 1000 * len(stocks)}
    parts["total"] = parts["site"] + parts["steel"] + parts["joints"] + parts["stocks"]
    return parts
