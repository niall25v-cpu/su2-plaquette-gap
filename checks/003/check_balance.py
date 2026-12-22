"""Projection identities and the finite boundary test in a binary spin ring."""

from itertools import product
from math import sqrt

import numpy as np


def keep(s, w, omit):
    # Symmetric Euclidean representative after conjugating by square root mass.
    outside = [i for i in range(s.shape[1]) if i not in omit]
    _, c = np.unique(s[:, outside], axis=0, return_inverse=True)
    c = c.reshape(-1)
    U = w[:, None] * (c[:, None] == np.arange(c.max() + 1))
    U /= np.linalg.norm(U, axis=0)
    return U


def calc(J, length, rng, N=7):
    s = np.array(list(product([-1.0, 1.0], repeat=N)))
    w = np.exp(0.5 * J * np.sum(s * np.roll(s, 1, axis=1), axis=1))
    w /= np.linalg.norm(w)
    I = np.eye(len(w))
    U = [keep(s, w, {j}) for j in range(N)]
    Q = [I - a @ a.T for a in U]
    B = sum(Q)
    rate, basis = np.linalg.eigh(B)
    assert abs(rate[0]) < 1.0e-11 and rate[1] > 0
    blocks = []
    for x in range(N):
        inside = {(x + j) % N for j in range(length)}
        bd = {(x - 1) % N, (x + length) % N}
        E = keep(s, w, inside)
        P = E @ E.T
        BS = sum(Q[i] for i in inside)
        D = sum(Q[i] for i in bd)
        blocks.append((P, BS, D, bd, set(range(N)) - bd - inside))
        if x == 0:
            # All other translates have the same law. Compute the full supremum.
            gamma = np.linalg.eigvalsh(BS + P)[0]
            Y = E.T @ D @ E
            y, O = np.linalg.eigh(Y)
            nz = y > 1.0e-9
            G = (I - P) @ D @ E
            assert np.linalg.norm(G @ O[:, ~nz]) < 1.0e-9
            R = G @ (O[:, nz] / np.sqrt(y[nz]))
            z, T = np.linalg.eigh(BS + P)

            def corr(t, T=T, R=R, z=z):
                V = (T.T @ R) * np.sqrt(np.exp(-t * z) / z)[:, None]
                return np.linalg.eigvalsh(V.T @ V)[-1]

            value = corr(0)
            assert corr(1) <= value * np.exp(-gamma) + 1.0e-11
            p = length / 2
            lower = gamma * max(1 - sqrt(value / p), 0)
            assert lower <= rate[1] + 1.0e-9
    for f in [basis[:, 1]] + [rng.normal(size=len(w)) for _ in range(6)]:
        f -= w * (w @ f)
        f /= np.linalg.norm(f)
        bf = B @ f
        V = f @ bf
        dy = Y0 = Nu = M = W = rem = pair = 0.0
        for P, BS, D, bd, far in blocks:
            h = P @ f
            H = f - h
            G = (I - P) @ D @ h
            dy -= 2 * H @ bf / length
            Y0 += H @ H / length
            W += sum(H @ Q[i] @ H for i in far) / length
            M += f @ D @ h / 2
            Nu += h @ D @ h / 2
            rem += (h - (1 + p) * f) @ D @ (h - (1 + p) * f) / 2
            pair += H @ G
        support = abs(basis.T @ f) > 1.0e-9
        cutoff = max(rate[support])
        assert M + 2.0e-9 >= (1 + p - p * cutoff / gamma) * V
        if cutoff < gamma:
            assert -pair / np.sqrt(length * V * 2 * Nu) + 2.0e-8 >= sqrt(p) * (
                1 - cutoff / gamma
            )
        assert abs(-dy / 2 - V - (V - M) / p - W) < 2.0e-9
        assert (
            abs(Nu - (1 + p) ** 2 * V - p * (1 + p) * dy - 2 * p * (1 + p) * W - rem)
            < 2.0e-9
        )
        assert abs(pair - 2 * (M - Nu)) < 2.0e-9
        assert abs(pair) <= sqrt(length * V * value * 2 * Nu) + 2.0e-8
        assert sqrt(Nu) <= (1 + sqrt(p * value)) * sqrt(V) + 1.0e-9
        assert -dy / 2 >= (1 - sqrt(value / p)) * V + W - 1.0e-9
        assert Y0 <= V / gamma + 1.0e-9
    print(
        f"J={J:.2f} length={length}   D(0)={value:.6f}  threshold={p:.2f}   predicted >={lower:.6f}   actual {rate[1]:.6f}"
    )


if __name__ == "__main__":
    rng = np.random.default_rng(4551)
    for J in [0.1, 0.5, 1.0, 1.3]:
        for length in [1, 2, 3, 4]:
            calc(J, length, rng)
    print("16 ring/block combinations, each with a slow mode and six mixtures, passed.")
    print("Binary tests only. These numbers are not estimates for the SU(2) vacuum.")
