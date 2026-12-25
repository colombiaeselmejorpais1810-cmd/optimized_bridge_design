# catalogue.py: the 198 steel stocks of Bridge Designer.
# From Santiago's labs: bar_area, tube_area, tube_wall (py05 / s4-cat), the tube I (s2-comp),
# the strength formulas (s2-ten, s2-comp) and the cost formula (s2-cost).
# New tonight: a stock is now three whole numbers (mat, sec, size), and everything is in kN, m, $.
import math

WIDTHS = [30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80,
          90, 100, 110, 120, 130, 140, 150, 160, 170, 180,
          190, 200, 220, 240, 260, 280, 300, 320, 340, 360, 400, 500]

STEELS = ["CS", "HSS", "QTS"]                 # mat = 0, 1, 2
FY = [250000.0, 345000.0, 485000.0]           # yield strength, kPa (kN per m²)
PRICE = [[4.3, 6.3], [5.6, 7.0], [6.0, 7.7]]  # $ per kg: PRICE[mat][sec], sec 0 = bar, 1 = tube
E = 200_000_000                               # kPa
DENSITY = 7850                                # kg per m³
PI2 = 9.8696044                               # pi squared, as Bridge Designer uses it


def bar_area(w):
    return w * w * 1e-6


def tube_area(w, t):
    return (w * w - (w - 2 * t) * (w - 2 * t)) * 1e-6


def tube_wall(w):
    return max(w // 20, 2)


def area(sec, size):
    w = WIDTHS[size]
    if sec == 0:
        return bar_area(w)
    return tube_area(w, tube_wall(w))


def moment(sec, size):
    w = WIDTHS[size]
    if sec == 0:
        return w ** 4 / 12 * 1e-12          # a solid bar has an I too
    t = tube_wall(w)
    return (w ** 4 - (w - 2 * t) ** 4) / 12 * 1e-12


def tension_strength(mat, sec, size):
    return 0.95 * FY[mat] * area(sec, size)   # kN


def compression_strength(mat, sec, size, L):
    A = area(sec, size)
    I = moment(sec, size)
    fy = FY[mat]
    lam = (L ** 2 * fy * A) / (PI2 * E * I)
    if lam <= 2.25:
        return 0.9 * 0.66 ** lam * fy * A
    return (0.9 * 0.88 * fy * A) / lam       # kN


def cost_per_metre(mat, sec, size):
    # mass of one metre (kg) x price per kg x 2, because the bridge has two trusses
    return area(sec, size) * DENSITY * PRICE[mat][sec] * 2


def all_stocks():
    stocks = []
    for mat in range(3):
        for sec in range(2):
            for size in range(len(WIDTHS)):
                stocks.append((mat, sec, size))
    return stocks


def name(mat, sec, size):
    w = WIDTHS[size]
    if sec == 0:
        return f"{STEELS[mat]} {w}x{w} bar"
    return f"{STEELS[mat]} {w}x{w}x{tube_wall(w)} tube"
