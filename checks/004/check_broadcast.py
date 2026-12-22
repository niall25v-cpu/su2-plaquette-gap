"""Exact finite sums for the moment identities and sign example in draft 004."""

from fractions import Fraction as Fr
from itertools import product
from math import ceil, log, log10

import numpy as np


def qmul(a, b):
    return (
        a[0] * b[0] - sum(x * y for x, y in zip(a[1:], b[1:], strict=True)),
        a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
        a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1],
        a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0],
    )


Q8 = tuple(tuple(s * int(i == j) for i in range(4)) for j in range(4) for s in (1, -1))


def quaternion():
    # Q8 reproduces Haar moments through degree three by central symmetry and isotropy.
    xi = Fr(4, 5)
    for s in (1, -1):
        law = {u: Fr(1, 8) * (1 + xi * s * u[0]) for u in Q8}
        for g in range(1, 8):
            assert sum(law.values()) == 1
            assert sum(u[0] * p for u, p in law.items()) == s * (xi / 4) ** g
            assert sum(u[0] ** 2 * p for u, p in law.items()) == Fr(1, 4)
            nxt = dict.fromkeys(Q8, Fr(0))
            for u, p in law.items():
                for v in Q8:
                    nxt[qmul(u, v)] += p * (1 + xi * v[0]) / 8
            law = nxt
    print(
        "quaternion loop mean and second moment: exact fractions for both signs, lengths 1 to 7"
    )
    # Isotropic quadrature for grad on the radius-two sphere.
    l2 = sum(Fr(u[0] ** 2, 8) for u in Q8)
    grad = sum(Fr(1 - u[0] ** 2, 32) for u in Q8)
    assert grad / l2 == Fr(3, 4)
    # The dot-product identity for a surviving temporal pair on one link.
    a = (Fr(3, 5), Fr(4, 5), 0, 0)
    b = (0, Fr(5, 13), Fr(12, 13), 0)
    prod = sum(qmul(a, u)[0] * qmul(b, u)[0] for u in Q8) / 8
    assert prod == sum(x * y for x, y in zip(a, b, strict=True)) / 4
    print(
        "radius-two half-trace energy / variance = 3/4 and temporal dot product passed"
    )


def broadcast_moments():
    theta = Fr(9, 10)
    kappa = Fr(1, 5)
    g = 4
    for depth in range(1, 4):
        n = 2**depth
        mass = mean = second = root_product = Fr(0)
        # Fix the root at +1, then integrate the global fair root by symmetry.
        for flips in product((-1, 1), repeat=2 * n - 2):
            negatives = flips.count(-1)
            p = ((1 - theta) / 2) ** negatives * ((1 + theta) / 2) ** (
                len(flips) - negatives
            )
            tree = [0, 1]
            for i, x in enumerate(flips, start=2):
                tree.append(tree[i // 2] * x)
            total = sum(tree[n:])
            mass += p
            mean += p * kappa**g * total / n
            root_product += p * Fr(total**2 - n, n**2)
            second += p * (Fr(1, 4 * n) + kappa ** (2 * g) * Fr(total**2 - n, n**2))
        b = kappa**g * theta**depth
        geom = sum((2 * theta**2) ** (-j) for j in range(depth)) / 2
        assert mass == 1 and mean == b
        assert root_product == theta ** (2 * depth) * geom
        assert second == Fr(1, 4 * n) + b**2 * geom
        print(
            f"depth {depth}: exact leaf pairs and loop variance passed for {2 ** (2 * n - 2)} noise configurations"
        )


def sign_test():
    # The sign identity holds for any symmetric nonzero F. This finite law tests
    # the identity directly, separately from the tree moment calculation.
    values = (-9, -3, -1, 1, 3, 9)
    probs = tuple(Fr(k, 12) for k in (1, 2, 3, 3, 2, 1))
    absm = sum(abs(x) * p for x, p in zip(values, probs, strict=True))
    var = sum(x * x * p for x, p in zip(values, probs, strict=True))
    mass = same = right = left = Fr(0)
    for i, j in product(range(len(values)), repeat=2):
        x, y = values[i], values[j]
        p = probs[i] * probs[j] * Fr((x + y) ** 2, 2) / var
        mass += p
        same += (x * y > 0) * p
        left += (x > 0) * p
        right += (y > 0) * p
    assert mass == 1 and left == right == Fr(1, 2)
    assert same - Fr(1, 2) == absm**2 / (2 * var)
    print(
        f"sign comparison under a squared sum: fair marginals, agreement {same} from a baseline of 1/2"
    )


def scaling():
    theta = 0.9
    kappa = 0.2
    c = 8
    assert c > 2 * log(1 / kappa) / log(2 * theta**2)
    for g in (4, 16, 64, 256):
        d = ceil(c * g)
        loggain = 2 * g * log10(kappa) + d * log10(2 * theta**2)
        logcost = log10(g / 4) - loggain
        ratio = 10 ** (-loggain) / 4 + 0.5 * sum(
            (2 * theta**2) ** (-j) for j in range(d)
        )
        print(
            f"g={g:3d}, tree depth={d:4d}: log10(rate upper bound)={logcost:.5f}, agreement bias lower bound={0.5 / ratio:.8f}"
        )
    assert logcost < -50 and 0.5 / ratio > 0.38


def haar_comparison():
    # Direct test of the conditional Haar comparison on S^3 for x=Re(U)
    # in the smooth tilt exp(t*x), with the exact radial density.
    r = np.arange(1, 257) * np.pi / 257
    x = np.cos(r)
    for t in (0.0, 0.2, 1.0, 3.0, 5.0):
        w = np.sin(r) ** 2 * np.exp(t * x)
        w /= w.sum()
        eps = np.exp(-2 * t)
        var = w @ (x - w @ x) ** 2
        grad = w @ ((1.0 - x * x) / 4)
        assert var >= eps / 4 - 1.0e-12
        assert var <= 4 * grad / (3 * eps**2) + 1.0e-12
        if t == 0:
            np.testing.assert_allclose([var, grad], [0.25, 3.0 / 16])
    print("one-link Haar comparison: five smooth radial tilts by 256-node quadrature")


if __name__ == "__main__":
    quaternion()
    broadcast_moments()
    sign_test()
    scaling()
    haar_comparison()
