"""Enumerate the sparse surface tree of Section 5. Check the lifetime algebra."""

from collections import defaultdict
from itertools import pairwise, product

import numpy as np


def surface(L, q):
    lines = sorted(set(range(0, L, q)) | {L - 1})
    grid, tails = defaultdict(set), {}

    def link(a, b):
        grid[a].add(b)
        grid[b].add(a)

    for axis, side in product(range(3), (0, L - 1)):

        def node(i, j, axis=axis, side=side):
            a = [i, j]
            a.insert(axis, side)
            return tuple(a)

        for line in lines:
            for i in range(L - 1):
                link(node(line, i), node(line, i + 1))
                link(node(i, line), node(i + 1, line))
        for left, right in pairwise(lines):
            for i in range(left + 1, right):
                for j in range(L):
                    if j not in lines:
                        x = node(i, j)
                        assert x not in tails
                        tails[x] = node(i - 1, j)
    root = (0, 0, 0)
    queue = [root]
    seen = {root}
    for x in queue:
        for y in grid[x]:
            if y not in seen:
                queue.append(y)
                seen.add(y)
    assert seen == set(grid)
    assert not (seen & set(tails))
    N = L**3 - (L - 2) ** 3
    assert len(seen) + len(tails) == N
    assert len(seen) <= 12 * L * len(lines)
    depth = 0
    for start in tails:
        x = start
        d = 0
        while x not in grid:
            d += 1
            assert d < q
            x = tails[x]
        assert x != root
        depth = max(depth, d)
    return (len(seen) - 1) * q / N, depth


if __name__ == "__main__":
    sizes = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 21, 25, 32, 40, 48]
    cases = [surface(L, q) for L in sizes for q in range(1, L)]
    print(
        f"{len(cases)} connected grids with full surface coverage, no chain cycles, radius bounds passed."
    )
    print(
        f"Largest (number of grid tree edges) * q / N = {max(t[0] for t in cases):.6f}"
    )
    rng = np.random.default_rng(4702)
    for _ in range(500):
        lam = rng.uniform(0.0, 40.0, size=30)
        mass = rng.dirichlet(np.ones(len(lam)))
        u = rng.random() * 8
        weights = mass * np.exp(-u * lam)
        rate = (weights @ lam) / weights.sum()
        assert np.log(weights.sum()) <= -u * rate + 1.0e-12
        assert rate <= mass @ lam + 1.0e-12
    print(
        "The sign of the lifetime inequality passed for 500 positive mixtures of rates."
    )
