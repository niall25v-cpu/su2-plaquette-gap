"""Counts and the boundary incidence estimate on the cubic lattice."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product


def shift(x, i):
    return tuple(a + (k == i) for k, a in enumerate(x))


def cube(L):
    verts = list(product(range(L), repeat=3))
    inside = {(x, i) for x in verts for i in range(3) if x[i] < L - 1}
    rows = defaultdict(set)
    for x in product(range(-1, L + 1), repeat=3):
        for i, j in combinations(range(3), 2):
            face = {(x, i), (x, j), (shift(x, i), j), (shift(x, j), i)}
            for e in face & inside:
                rows[e] |= face - inside
    bd = set().union(*rows.values())
    n = L * L * (L - 1)
    b = 6 * L * L - 4 * L
    assert Counter(j for _, j in inside) == {i: n for i in range(3)}
    assert Counter(j for _, j in bd) == {i: b for i in range(3)}
    col = Counter(k for r in rows.values() for k in r)
    assert max(map(len, rows.values())) <= 6
    degree = max(sum(col[k] for k in r) for r in rows.values())
    assert degree <= 14 and max(col.values()) <= 4
    assert Q(n, b) == Q(L * (L - 1), 6 * L - 4) >= Q(L, 8)
    for m in range(1, L + 1):
        # Count the inside links left after erosion by m layers.
        core = max(L - 2 * m, 0)
        lost = n - max(core - 1, 0) * core**2
        assert lost * L <= 8 * m * n
    print(
        f"L={L:2d}  n={n:5d}  b={b:5d}  p={Q(n, b)}  maximum incidence row sum={degree}"
    )


if __name__ == "__main__":
    for L in list(range(2, 11)) + [12, 16, 20]:
        cube(L)
    assert 24 * 14**2 < 69**2
    assert 69**4 * 32**2 < 128**5
    assert 512**4 >= 128**5
    print("Cube counts, incidence, collar bound and late-time constants passed.")
