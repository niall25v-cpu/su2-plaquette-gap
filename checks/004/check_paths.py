"""Finite product tests for the square-root and conditional redraw inequalities.

The examples are finite quadratures or exact sums up to floating-point roundoff.
No Monte Carlo estimates are used.
"""

import itertools as it

import numpy as np

ATOL = 2e-11


def check_le(a, b):
    assert a <= b + ATOL, (a, b)


def table(marginals):
    states = np.array(list(it.product(*(range(len(p)) for p in marginals))))
    mass = np.prod([p[states[:, j]] for j, p in enumerate(marginals)], axis=0)
    np.testing.assert_allclose(mass.sum(), 1, atol=ATOL)
    return states, mass


def energy(y, probs):
    arr = y.reshape([len(p) for p in probs])
    costs = []
    for j, p in enumerate(probs):
        rest = np.moveaxis(arr, j, 0).reshape(len(p), -1)
        var = p @ (rest**2) - (p @ rest) ** 2
        restmass = 1.0
        for k, r in enumerate(probs):
            if k != j:
                restmass = np.multiply.outer(restmass, r)
        costs.append(var @ np.ravel(restmass))
    return np.array(costs)


def stats(p, z, y):
    base = np.bincount(z, weights=p)
    tilt = np.bincount(z, weights=p * y * y)
    norm = tilt.sum()
    v2 = norm - (np.sqrt(base * tilt).sum()) ** 2
    if norm == 0:
        return 0.0, 0.0, 0.0
    tv = np.abs(tilt / norm - base).sum() / 2
    check_le(norm * tv**2, v2)
    return norm, v2, tv


def all_events():
    ps = [np.array([t, 1 - t]) for t in [0.47, 0.61, 0.36]]
    x, p = table(ps)
    z = x.sum(axis=1) % 2
    eps = 2 * min(t.min() for t in ps)
    for mask in range(2 ** len(p)):
        y = ((mask >> np.arange(len(p))) & 1).astype(float)
        _, v2, _ = stats(p, z, y)
        check_le(v2, 24 * energy(y, ps).sum() / (eps**2 * len(ps)))
    print("three biased bits: all 256 indicator weights passed")


def conditional_groups():
    # The second bit in each raw coordinate is hidden from the reported product.
    prior = np.array([0.36, 0.64])
    joint = []
    orig = []
    total = 0.0
    rhs = 0.0
    roottotal = 0.0
    eps = 0.60
    for r, pr in enumerate(prior):
        probs = []
        for j in range(5):
            t = 0.32 + 0.06 * ((2 * j + r) % 7)
            probs.append(np.array([0.18 * t, 0.82 * t, 0.71 * (1 - t), 0.29 * (1 - t)]))
        x, p = table(probs)
        bit = x // 2
        z = 2 * ((bit[:, :2].sum(axis=1) + r) % 2) + bit[:, 2:].sum(axis=1) % 2
        sign = np.where((z == 0) | (z == 3), 1.0, -1.0)
        y = 1.1 + 0.78 * sign + 0.19 * r + 0.4 * np.cos(((x % 2) @ np.arange(1, 6)) + r)
        c = energy(y, probs)
        bound = 24 / eps**2 * (c[:2].sum() / 2 + c[2:].sum() / 3)
        n, v2, _ = stats(p, z, y)
        check_le(v2, bound)
        roottotal += pr * v2
        rhs += pr * bound
        total += pr * n
        joint.extend(pr * np.bincount(z, weights=p * y * y))
        orig.extend(pr * n * np.bincount(z, weights=p))
    tv = np.abs(np.array(joint) - orig).sum() / (2 * total)
    check_le(tv**2, roottotal / total)
    check_le(roottotal, rhs)
    # The original conditional law must keep the changed marginal of R.
    np.testing.assert_allclose(
        np.reshape(joint, (2, 4)).sum(1), np.reshape(orig, (2, 4)).sum(1)
    )
    print(
        f"two products with hidden coordinates: TV={tv:.8f}, squared TV={tv**2:.8f}, root variance / norm={roottotal / total:.8f}"
    )


def check_mixture():
    # Explicitly integrate the latent marks, including rare failures.
    m = 9
    eps = 0.88
    ps = [np.array([t, 1 - t]) for t in np.linspace(0.44, 0.56, m)]
    x, p = table(ps)
    z = x.sum(axis=1) % 2
    markprob = np.column_stack([eps / (2 * q[x[:, j]]) for j, q in enumerate(ps)])
    assert np.min(markprob) >= eps**2
    # Rows are raw inputs. Columns are full label vectors.
    labels = x.copy()
    post = np.ones((len(x), len(labels)))
    for j in range(m):
        h = markprob[:, j, None]
        post *= np.where(labels[None, :, j], h, 1 - h)
    np.testing.assert_allclose(post.sum(1), 1.0)
    joint = p[:, None] * post
    good = labels.sum(axis=1) >= m * eps**2 / 2
    worst = post[:, ~good].sum(axis=1).max()
    assert worst > 0
    check_le(worst, np.exp(-m * eps**2 / 8))
    pl = joint.sum(0)
    np.testing.assert_allclose(joint[z == 0].sum(0)[good], 0.5 * pl[good], atol=1e-14)
    reports = [
        1.0 + 0.82 * (-1.0) ** z,
        np.sin(x @ np.arange(1, m + 1)),
        (x.sum(1) == 0).astype(float),
        1.0 + 1.0e-4 * (x[:, 0] - 0.5),
        np.ones(len(x)),
    ]
    for y in reports:
        _, v2, _ = stats(p, z, y)
        b2 = (y * y) @ joint
        bg = np.sqrt(b2[good].sum() / pl[good].sum())
        mix = sum(
            (
                (
                    np.sqrt((y[z == k] ** 2) @ joint[z == k][:, good])
                    - np.sqrt(0.5 * b2[good])
                )
                ** 2
            ).sum()
            for k in (0, 1)
        )
        bad = ((np.abs(y) - bg) ** 2) @ joint[:, ~good].sum(1)
        en = energy(y, ps).sum()
        var = p @ (y - p @ y) ** 2
        check_le(v2, mix + bad)
        check_le(mix, 4 * en / (eps**2 * m))
        check_le(bad, 6 * worst * var)
        check_le(v2, 24 * en / (eps**2 * m))
    print(
        f"512 inputs x 512 mark vectors: five weights passed, maximum conditional failure={worst:.9g}"
    )


def noncommuting():
    group = list(it.permutations(range(3)))
    mult = np.array(
        [[group.index(tuple(a[k] for k in b)) for b in group] for a in group]
    )
    inv = (mult == 0).argmax(axis=1)
    assert (mult != mult.T).any()
    ps = [np.roll(np.array([2, 3, 4, 3, 1, 2]) / 15, j) for j in range(4)]
    x, p = table(ps)
    z = mult[mult[mult[mult[x[:, 0], 2], inv[x[:, 1]]], x[:, 2]], x[:, 3]]
    eps = 6 * min(q.min() for q in ps)
    for j in range(4):
        unif = ps.copy()
        unif[j] = np.ones(6) / 6
        _, u = table(unif)
        idx = np.delete(x, j, axis=1) @ np.array([36, 6, 1])
        mass = np.bincount(6 * idx + z, weights=u).reshape(-1, 6)
        np.testing.assert_allclose(mass, mass.mean(1)[:, None] * np.ones((1, 6)))
    for mask in range(64):
        y = 0.4 + ((mask >> z) & 1) + 0.17 * np.cos(x[:, 0] - x[:, 1])
        _, v2, _ = stats(p, z, y)
        check_le(v2, 24 * energy(y, ps).sum() / (eps**2 * 4))
    print(
        "noncommuting S3: all four erasure positions and 64 weighted product events passed"
    )


if __name__ == "__main__":
    all_events()
    conditional_groups()
    check_mixture()
    noncommuting()
