"""Enumerate two squares, their full invariant subspace and two clock windows.

The group is Z/2. No dynamics is simulated. Operators are represented in
Euclidean coordinates after multiplication by the square root of the law.
"""

import itertools as it
import math

import numpy as np

edges = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 4), (4, 5), (5, 2)]
m = len(edges)
assert m == 7
left, right = 15, 114  # shared edge index 1
cycles = [left, right, left ^ right]
configs = np.arange(1 << m)
bits = (configs[:, None] >> np.arange(m)) & 1
spin = 1.0 - 2.0 * bits
delta = 0.75
atol = 3e-10


def parity(mask):
    return (bits @ ((mask >> np.arange(m)) & 1)) % 2


z = 2 * parity(left) + parity(right)
obs = np.eye(4)[z]


def check_le(a, b):
    assert a <= b + atol, (a, b)


def forest():
    # Enumerate vertex transformations to identify all orbits.
    orbit_count = 0
    todo = set(configs.tolist())
    while todo:
        x = todo.pop()
        orbit = set()
        for flips in it.product((0, 1), repeat=6):
            y = x
            for j, (u, v) in enumerate(edges):
                y ^= (flips[u] ^ flips[v]) << j
            orbit.add(y)
        assert np.array_equal(np.array(sorted(orbit)), configs[z == z[x]])
        orbit_count += 1
        todo -= orbit
    assert orbit_count == 4
    count = 0
    for mask in configs:
        if any(mask & cyc == cyc for cyc in cycles):
            continue
        count += 1
        for val in np.unique(configs & mask):
            ct = np.bincount(z[(configs & mask) == val], minlength=4)
            assert ct.max() == ct.min()
    np.testing.assert_array_equal(
        parity(left ^ right), parity(left ^ right)[configs ^ 2]
    )
    np.testing.assert_array_equal(1 - parity(left), parity(left)[configs ^ 2])
    np.testing.assert_array_equal(1 - parity(right), parity(right)[configs ^ 2])
    print(
        f"two squares: {orbit_count} gauge orbits and {count} forests, shared redraw preserves the perimeter"
    )


def clocks(adj, eps, collections):
    ring = -math.expm1(-delta)
    first = {}
    for mask in range(128):
        q = ring ** mask.bit_count() * (1 - ring) ** (m - mask.bit_count())
        eligible = sum(
            1 << j for j in range(m) if (mask >> j) & 1 and not adj[j] & mask
        )
        first[eligible] = first.get(eligible, 0) + q
    joint = first
    if collections == 2:
        joint = {}
        for l, p in first.items():
            for r, q in first.items():
                joint[l & r] = joint.get(l & r, 0) + p * q
    assert abs(sum(joint.values()) - 1) < atol
    prob = 0.0
    for eligible, p in joint.items():
        for marks in range(128):
            if marks & ~eligible:
                continue
            survives = any((marks & c) == 0 for c in cycles)
            if survives:
                prob += (
                    p
                    * (eps ** marks.bit_count())
                    * (1 - eps) ** (eligible.bit_count() - marks.bit_count())
                )
    d = max(mask.bit_count() for mask in adj)
    c = -math.log1p(-eps * ring**collections * math.exp(-collections * d * delta)) / (
        1 + d * d
    )
    check_le(prob, min(1.0, sum(math.exp(-c * k.bit_count()) for k in cycles)))
    check_le(prob, 6**2 * math.exp(-c))  # girth four, unique short paths of length one
    return prob


def projections(weights):
    vs = np.sqrt(weights)
    p = []
    for j in range(m):
        other = configs ^ (1 << j)
        proj = np.zeros((128, 128))
        den = weights + weights[other]
        proj[configs, configs] = weights / den
        proj[configs, other] = vs * vs[other] / den
        np.testing.assert_allclose(proj @ proj, proj, atol=atol)
        p.append(proj)
    return p


def analyse(label, weights, adj):
    weights = weights / weights.sum()
    v = np.sqrt(weights)
    p = projections(weights)
    eps = min(1.0, min(2 * np.min(np.diag(mat)) for mat in p))
    for i, j in it.combinations(range(m), 2):
        if not adj[i] & (1 << j):
            np.testing.assert_allclose(p[i] @ p[j], p[j] @ p[i], atol=atol)
    p1, p2 = (clocks(adj, eps, c) for c in (1, 2))
    check_le(p1, p2)
    b = m * np.eye(128) - sum(p)
    rates, vecs = np.linalg.eigh(b)
    kernel = (vecs * np.exp(-delta * rates)) @ vecs.T
    np.testing.assert_allclose(kernel @ v, v, atol=atol)
    centered = v[:, None] * (obs - weights @ obs)
    u, s, _ = np.linalg.svd(centered, full_matrices=False)
    u = u[:, s > 1.0e-10]
    assert u.shape[1] == 3
    # These extrema cover every centred invariant function, including real linear combinations.
    largest = np.linalg.norm(kernel @ u, 2) ** 2
    smallest = np.linalg.eigvalsh(u.T @ b @ u)[0]
    check_le(largest, p1)
    check_le(-np.log(p1) / (2 * delta), smallest)
    check_le(smallest, 4.0)
    ratio = 0.0
    for mask in range(1, 15):
        f = ((mask >> z) & 1).astype(float)
        f0 = f - f.mean()
        bound = np.max(np.abs(f0))
        check_le(abs(weights @ f0), p1 * bound)
        mat = (kernel * f0) @ kernel
        op = np.abs(np.linalg.eigvalsh(mat)).max()
        ratio = max(ratio, op / bound)
        check_le(op, p2 * bound)
    print(
        f"{label}: eps={eps:.7f}, full orbit space minimum energy={smallest:.7f}, contraction={largest:.7f} <= p1={p1:.7f}, multiplier={ratio:.7f} <= p2={p2:.7f}"
    )
    if label == "product":
        np.testing.assert_allclose(
            [smallest, largest], [4.0, np.exp(-8 * delta)], atol=atol
        )


if __name__ == "__main__":
    forest()
    analyse("product", np.ones(128), [0] * m)
    fields = np.array([0.03, 0.12, -0.03, -0.14, 0.05, 0.06, -0.08])
    w = np.exp(spin @ fields + 0.31 * np.sum(spin * np.roll(spin, 1, axis=1), axis=1))
    neighbours = [(1 << ((j - 1) % m)) | (1 << ((j + 1) % m)) for j in range(m)]
    analyse("interacting", w, neighbours)
