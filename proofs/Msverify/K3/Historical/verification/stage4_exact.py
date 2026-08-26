"""Exact independent checks for the Stage 4 finite certificates.

Run from the repository root with:

    uv run python proofs/Msverify/K3/Historical/verification/stage4_exact.py

No optimization solver is used.  Every decision is made with
``fractions.Fraction`` or finite enumeration.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product


def divergence(nodes, arcs, flow):
    out = {v: F(0) for v in nodes}
    for a, (u, v) in enumerate(arcs):
        out[u] += flow[a]
        out[v] -= flow[a]
    return out


def endpoint_supply(nodes, source, terminals, demands):
    out = {v: F(0) for v in nodes}
    out[source] += sum(demands)
    for t, d in zip(terminals, demands):
        out[t] -= d
    return out


def add_path(flow, path, weight):
    for a in path:
        flow[a] += weight


def all_paths(arcs, source, terminal):
    succ = {}
    for a, (u, v) in enumerate(arcs):
        succ.setdefault(u, []).append((a, v))
    ans = []

    def visit(v, path, seen):
        if v == terminal:
            ans.append(tuple(path))
            return
        for a, w in succ.get(v, []):
            if w not in seen:
                visit(w, path + [a], seen | {w})

    visit(source, [], {source})
    return sorted(ans)


def potential(x, load):
    return sum((load[a] - x[a]) ** 2 for a in range(len(x)))


def routing_load(n_arcs, demands, routing):
    y = [F(0)] * n_arcs
    for d, path in zip(demands, routing):
        add_path(y, path, d)
    return y


def check_h04():
    nodes = ("s", "A", "B", "C", "D", "E", "F", "t1", "t2")
    arcs = (
        ("s", "A"), ("s", "B"), ("A", "D"), ("B", "D"),
        ("B", "C"), ("C", "F"), ("C", "E"), ("D", "E"),
        ("D", "F"), ("E", "t2"), ("E", "t1"), ("F", "t1"),
    )
    demands = (F(7), F(7))
    paths = (
        (
            (0, 2, 7, 10), (0, 2, 8, 11), (1, 3, 7, 10),
            (1, 3, 8, 11), (1, 4, 5, 11), (1, 4, 6, 10),
        ),
        ((0, 2, 7, 9), (1, 3, 7, 9), (1, 4, 6, 9)),
    )
    assert all_paths(arcs, "s", "t1") == sorted(paths[0])
    assert all_paths(arcs, "s", "t2") == sorted(paths[1])

    commodity = [[F(0)] * len(arcs) for _ in range(2)]
    for path, weight in (
        ((1, 4, 5, 11), F(5, 4)),
        ((1, 4, 6, 10), F(7, 20)),
        ((0, 2, 8, 11), F(27, 5)),
    ):
        add_path(commodity[0], path, weight)
    add_path(commodity[1], (1, 4, 6, 9), F(7))
    for i in range(2):
        want = endpoint_supply(nodes, "s", (("t1", "t2")[i],), (F(7),))
        assert divergence(nodes, arcs, commodity[i]) == want
    x = [commodity[0][a] + commodity[1][a] for a in range(len(arcs))]
    expected_x = [
        F(27, 5), F(43, 5), F(27, 5), 0, F(43, 5), F(5, 4),
        F(147, 20), 0, F(27, 5), 7, F(7, 20), F(133, 20),
    ]
    assert x == expected_x

    current = ((1, 4, 5, 11), (0, 2, 7, 9))
    y = routing_load(len(arcs), demands, current)
    base = potential(x, y)
    assert base == F(17573, 100)
    increases = []
    for i in range(2):
        for alt in paths[i]:
            if alt == current[i]:
                continue
            moved = list(current)
            moved[i] = alt
            delta = potential(x, routing_load(len(arcs), demands, moved)) - base
            assert delta > 0
            increases.append(delta)
    assert increases == [
        F(4893, 10), F(455, 2), F(3241, 10), F(623, 10),
        F(14, 5), F(644, 5), F(7, 2),
    ]
    assert x[6] - y[6] - max(demands) == F(7, 20) > 0


def c4_good(e, xp, ye, selected):
    e1 = e[0]
    for a in range(len(xp)):
        upper = max((e[i] for i in selected[a]), default=F(0))
        if not -e1 <= ye[a] - xp[a] <= upper:
            return False
    return True


def check_h06():
    nodes = ("s", "u", "t1", "t2", "t3")
    arcs = (
        ("s", "u"), ("u", "t1"), ("u", "t2"),
        ("u", "t3"), ("s", "t1"), ("s", "t2"),
    )
    demands = (F(8), F(5), F(3))
    rounded = (F(6), F(3), F(3))
    commodity_paths = (
        (((0, 1), F(4)), ((4,), F(4))),
        (((5,), F(5)),),
        (((0, 3), F(3)),),
    )
    commodity = [[F(0)] * len(arcs) for _ in range(3)]
    for i, entries in enumerate(commodity_paths):
        for path, weight in entries:
            add_path(commodity[i], path, weight)
        want = endpoint_supply(nodes, "s", (("t1", "t2", "t3")[i],),
                               (demands[i],))
        assert divergence(nodes, arcs, commodity[i]) == want
    x = [sum(commodity[i][a] for i in range(3)) for a in range(len(arcs))]
    xp = [
        sum(commodity[i][a] * rounded[i] / demands[i] for i in range(3))
        for a in range(len(arcs))
    ]
    routing = ((0, 1), (0, 2), (0, 3))
    yd = routing_load(len(arcs), demands, routing)
    ye = routing_load(len(arcs), rounded, routing)
    selected = [
        {i for i, path in enumerate(routing) if a in path}
        for a in range(len(arcs))
    ]
    assert x == [7, 4, 0, 3, 4, 5]
    assert xp == [6, 3, 0, 3, 3, 3]
    assert c4_good(rounded, xp, ye, selected)
    assert yd[0] - x[0] - demands[0] == 1 > 0


def check_h07():
    demands = (F(8), F(5), F(4))
    rounded = (F(8), F(4), F(4))
    # Arc order: parallel lanes a,b, followed by the three terminal arcs.
    x = [F(17, 2), F(17, 2), 8, 5, 4]
    xp = [8, 8, 8, 4, 4]
    route_a = ((0, 2), (0, 3), (0, 4))
    route_b = ((1, 2), (1, 3), (1, 4))
    yes = []
    for routing in (route_a, route_b):
        ye = routing_load(5, rounded, routing)
        yd = routing_load(5, demands, routing)
        selected = [
            {i for i, path in enumerate(routing) if a in path}
            for a in range(5)
        ]
        assert c4_good(rounded, xp, ye, selected)
        assert any(abs(yd[a] - x[a]) > demands[0] for a in range(5))
        yes.append(ye)
    assert [(yes[0][a] + yes[1][a]) / 2 for a in range(5)] == xp


def ceil_fraction(z):
    return -((-z.numerator) // z.denominator)


def floor_fraction(z):
    return z.numerator // z.denominator


def window_data(d, e, commodity):
    n_arcs = len(commodity[0])
    x = [sum(commodity[i][a] for i in range(3)) for a in range(n_arcs)]
    p1 = [commodity[0][a] / d[0] for a in range(n_arcs)]
    p2 = [commodity[1][a] / d[1] for a in range(n_arcs)]
    xp = [
        e[0] * p1[a] + e[1] * p2[a] + commodity[2][a]
        for a in range(n_arcs)
    ]
    rho1, rho2 = d[0] - e[0], d[1] - e[1]
    upper = [
        max(F(0), rho2 * (1 - p2[a]) - rho1 * p1[a])
        for a in range(n_arcs)
    ]
    lower = [
        max(F(0), rho2 * p2[a] - rho1 * (1 - p1[a]))
        for a in range(n_arcs)
    ]
    return x, xp, upper, lower


def sstar_bounds(e, xp, upper, lower, p3):
    lo, hi = [], []
    p3 = set(p3)
    for a in range(len(xp)):
        base = xp[a] - (e[2] if a in p3 else 0)
        lo_g = max(F(0), base + lower[a] - e[1])
        up_g = base + e[1] - upper[a]
        lo.append(ceil_fraction(lo_g / e[1]))
        hi.append(floor_fraction(up_g / e[1]))
    return lo, hi


def check_h16():
    d, e = (F(7), F(5), F(3)), (F(6), F(3), F(3))
    commodity = [
        [F(7), 0, 0, 0],
        [0, F(5), 0, 0],
        [0, F(3, 2), F(3, 2), F(3, 2)],
    ]
    _, xp, upper, lower = window_data(d, e, commodity)
    assert xp == [6, F(9, 2), F(3, 2), F(3, 2)]
    assert upper[2:] == [2, 2] and lower[2:] == [0, 0]
    g = [F(6), F(3), 0, 0]
    for p3, exclusive in (((2,), 2), ((1, 3), 3)):
        total = [g[a] + (e[2] if a in p3 else 0) for a in range(4)]
        assert total[exclusive] - xp[exclusive] == F(3, 2)
        assert e[1] - upper[exclusive] == 1
        assert total[exclusive] - xp[exclusive] > e[1] - upper[exclusive]


def check_h18_h21():
    nodes = ("0", "2", "3", "4", "5")
    arcs = (
        ("0", "2"), ("0", "3"), ("0", "4"), ("0", "5"),
        ("2", "3"), ("2", "5"), ("3", "4"), ("4", "5"),
    )
    terminals = ("5", "2", "3")
    d, e = (F(45), F(11), F(6)), (F(42), F(6), F(6))
    decompositions = (
        (
            ((3,), F(7, 5)), ((2, 7), F(107, 10)),
            ((1, 6, 7), F(57, 5)), ((0, 5), F(41, 10)),
            ((0, 4, 6, 7), F(87, 5)),
        ),
        (((0,), F(11)),),
        (((1,), F(1, 10)), ((0, 4), F(59, 10))),
    )
    commodity = [[F(0)] * len(arcs) for _ in range(3)]
    for i, entries in enumerate(decompositions):
        assert sum(w for _, w in entries) == d[i]
        for path, weight in entries:
            add_path(commodity[i], path, weight)
        want = endpoint_supply(nodes, "0", (terminals[i],), (d[i],))
        assert divergence(nodes, arcs, commodity[i]) == want
    _, xp, upper, lower = window_data(d, e, commodity)
    assert xp == [
        F(959, 30), F(537, 50), F(749, 75), F(98, 75),
        F(1107, 50), F(287, 75), F(672, 25), F(553, 15),
    ]
    expected = {
        (1,): ([5, 0, 1, 0, 3, 0, 4, 6],
               [6, 1, 1, 0, 4, 0, 4, 6]),
        (0, 4): ([4, 1, 1, 0, 2, 0, 4, 6],
                 [5, 2, 1, 0, 3, 0, 4, 6]),
    }
    for p3, pair in expected.items():
        lo, hi = sstar_bounds(e, xp, upper, lower, p3)
        assert (lo, hi) == pair
        # S={0,2,3,5}: out={2,6}, in={7}; b(S)=0.
        rhs = hi[2] + hi[6] - lo[7]
        deficit = 0 - rhs
        repairable = [a for a in (2, 6) if hi[a] == 0]
        assert rhs == -1 and deficit == 1 and repairable == []
        # Raising only upper bounds 0 -> 1 changes neither outgoing bound.
        capped_hi = [max(z, 1) if z == 0 else z for z in hi]
        assert capped_hi[2] + capped_hi[6] - lo[7] == -1


def check_h28():
    half = (F(1, 2),) * 3
    assert all(half[i] + half[j] <= 1 for i, j in ((0, 1), (0, 2), (1, 2)))
    assert sum(half) == F(3, 2)
    integer_points = [
        z for z in product((0, 1), repeat=3)
        if z[0] + z[1] <= 1 and z[0] + z[2] <= 1 and z[1] + z[2] <= 1
    ]
    assert max(sum(z) for z in integer_points) == 1
    det = (
        1 * (0 * 1 - 1 * 1)
        - 1 * (1 * 1 - 1 * 0)
        + 0 * (1 * 1 - 0 * 0)
    )
    assert det == -2


def main():
    checks = (
        ("H04", check_h04),
        ("H06", check_h06),
        ("H07", check_h07),
        ("H16", check_h16),
        ("H18/H21", check_h18_h21),
        ("H28", check_h28),
    )
    for name, check in checks:
        check()
        print(f"{name}: exact certificate PASS")
    print(f"Stage 4 exact certificates: PASS ({len(checks)} groups)")


if __name__ == "__main__":
    main()
