"""Parity and the upper construction for loop magnitude bits.

We integrate a smooth synthetic tilt over three independent quaternion traces.
This checks the construction in a correlated radial law. It does not replace
the ground-state argument for the Wilson Hamiltonian.
"""

from itertools import product
from math import asin, exp, pi, sqrt

import numpy as np


def median():
    # P(|x| <= t) for the real part of a Haar unit quaternion.
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (hi + lo) / 2
        mass = 2 * (asin(mid) + mid * sqrt(1 - mid * mid)) / pi
        if mass < 0.5:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def all_marginals():
    checks = 0
    for n in range(2, 11):
        x = np.array(list(product((-1, 1), repeat=n)))
        allowed = x.prod(axis=1) == 1
        assert allowed.sum() == 2 ** (n - 1)
        loc = x[allowed]
        for mask in range(2**n - 1):
            use = [i for i in range(n) if mask & (1 << i)]
            codes = np.zeros(len(loc), dtype=int)
            for i in use:
                codes = 2 * codes + (loc[:, i] > 0)
            hist = np.bincount(codes, minlength=2 ** len(use))
            assert np.all(hist == 2 ** (n - 1 - len(use)))
            checks += 1
        for j in range(n):
            # Replacing one output with a fair bit gives the uniform law.
            p = allowed.astype(float) / allowed.sum()
            redraw = 0.5 * (p + p[np.arange(len(p)) ^ (1 << j)])
            np.testing.assert_allclose(redraw, 1.0 / len(p))
            np.testing.assert_allclose(0.5 * np.abs(p - redraw).sum(), 0.5)
    print(
        f"even parity, 2 through 10 bits: {checks} proper marginals uniform, every one-bit reset has TV 1/2"
    )


def bump(n, sign):
    center, width = (0.71, 0.19) if sign > 0 else (0.0, 0.29)
    z, q = np.polynomial.legendre.leggauss(n)
    x = center + width * z
    assert np.all(np.sign(np.abs(x) - median()) == sign)
    haar = q * width * (2 / pi) * np.sqrt(1 - x * x)
    val = np.exp(-1.0 / (1 - z * z))
    der = -2 * z / (width * (1 - z * z) ** 2) * val
    return x, haar, val, der


def integrate(n):
    t = 0.38
    eps = exp(-4 * t)
    lengths = (4, 6, 8)
    states = list(product((-1, 1), repeat=3))
    mass = []
    energy = []
    centered = []
    for s in states:
        data = []
        for j, sign in enumerate(s):
            shape = [1] * 3
            shape[j] = n
            data.append([u.reshape(shape) for u in bump(n, sign)])
        (x, wx, fx, dx), (y, wy, fy, dy), (z, wz, fz, dz) = data
        w = wx * wy * wz * np.exp(t * (x * y + y * z + x * z))
        a = fx * fy * fz
        c = (w * x * a).sum() / (w * a).sum()
        f = (x - c) * a
        mass.append((w * f**2).sum())
        centered.append((w * f).sum() / sqrt(mass[-1]))
        grad = (
            (fx + (x - c) * dx) * fy * fz,
            (x - c) * fx * dy * fz,
            (x - c) * fx * fy * dz,
        )
        energy.append(
            sum(
                l * (w * (1 - u * u) * v * v).sum() / 4
                for l, u, v in zip(lengths, (x, y, z), grad, strict=True)
            )
            / mass[-1]
        )
    assert min(mass) > 0 and np.max(np.abs(centered)) < 1.0e-12
    even = (np.prod(states, axis=1) == 1).astype(float)
    for target in (even / 4, np.arange(1, 9) / 36):
        amplitudes = np.sqrt(target / mass)
        reconstructed = amplitudes**2 * mass
        np.testing.assert_allclose(reconstructed, target, rtol=1.0e-12)
        assert abs(np.sqrt(target) @ centered) < 1.0e-12
    e = even @ energy / 4
    assert e >= 3 * eps**3 / 8 * sum(lengths)
    return e, np.array(energy)


if __name__ == "__main__":
    print(f"Haar magnitude median = {median():.10f}")
    all_marginals()
    small = integrate(44)
    large = integrate(72)
    np.testing.assert_allclose(small[1], large[1], rtol=1.0e-4)
    print(
        "three loops: all eight centred functions, both prescribed laws and both quadratures passed"
    )
    print(
        f"synthetic tilt only: even-parity Dirichlet quotients {small[0]:.6f} and {large[0]:.6f}"
    )
