"""Deterministic second moments for a finite grid, independent SU(2) Brownian links."""

import numpy as np

D = np.longdouble


def moments(n):
    h = D(1) / n
    # Discrete left integral plus twice the realised bracket.
    i = np.arange(n + 1, dtype=int)
    coeff = np.full(n + 1, D(4))
    coeff[0] = coeff[-1] = 2
    coeff[:n] += h
    K = np.r_[coeff, -2 * np.ones(2 * n, dtype=D)]
    i, j = np.r_[i, i[:-1], i[1:]], np.r_[i, i[1:], i[:-1]]
    link_rate = D(3) / 4
    m = 3 * link_rate
    a = np.arange(2 * n + 1, dtype=D) * h
    p = np.exp(-link_rate * a)
    q = np.exp(-m * a)
    r = np.exp(-2 * a)
    pairs = abs(i - j)
    var = pred = D(0)
    for off in range(0, len(i), 64):
        sl = slice(off, off + 64)
        u, v = i[sl, None], j[sl, None]
        L1, L2 = abs(u - i), abs(v - j)
        overlap = np.maximum(
            0,
            np.minimum(np.maximum(u, i), np.maximum(v, j))
            - np.maximum(np.minimum(u, i), np.minimum(v, j)),
        )
        # Strip off the non-overlap by conditioning on the endpoints of the overlap.
        common = p[L1 + L2 - 2 * overlap] * (1 + 3 * r[overlap]) / 4
        weights = (K[sl, None] * K) * q[L1 + L2] / 16
        var += np.sum(weights * common)
        pred += np.sum(weights * p[pairs[sl, None] + pairs]) / 4
    # Covariance with the true integral of Z, obtained by splitting at the two grid times.
    left = np.minimum(i, j) * h
    right = 1 - np.maximum(i, j) * h
    middle = pairs * h
    integ = np.exp(-m * middle) * (
        middle - (np.expm1(-2 * m * left) + np.expm1(-2 * m * right)) / (2 * m)
    )
    cov = np.sum(K * p[pairs] * integ) / 16
    target = (2 * m - 1 + np.exp(-2 * m)) / (2 * (2 * m) ** 2)
    error = var + target - 2 * cov
    loss = var - pred
    assert (
        var > pred > 0
        and 0 < loss <= error + 1.0e-13
        and cov * cov <= pred * target + 1.0e-12
    )
    if n == 1:
        assert np.isclose(
            pred,
            (
                3**2
                + (-2 * p[1]) ** 2 * 2
                + 4
                + 2
                * (3 * 2 * q[1] ** 2 - 2 * p[1] * q[1] * 10 + 4 * p[1] ** 2 * q[1] ** 2)
            )
            / 64,
            atol=1.0e-12,
        )
    return float(error), float(loss), float(loss / var), float(target)


if __name__ == "__main__":
    print(
        "Reference SU(2), duration one. Analytic moments evaluated in extended precision."
    )
    print("     n        MSE       shared cost     cost/Var      n*MSE      n*cost")
    for n in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]:
        err, loss, ratio, v = moments(n)
        print(
            f"{n:6d}  {err:.8f}   {loss:.8f}    {ratio:.8f}   {n * err:.6f}   {n * loss:.6f}"
        )
    assert abs(n * err - 147 / 16) < 0.021 and abs(n * loss - 507 / 64) < 0.018
    print(f"Variance of the target {v:.10f}")
