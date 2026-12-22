"""Check the shell identity and bounds by finite matrices on a binary ring.
The ring illustrates conditional expectations. It is not a Wilson model.
"""

from itertools import product

import numpy as np


def keep(states, w, omit):
    # Conjugate observables by sqrt(probability). Columns now form an
    # orthonormal basis for functions of the variables outside omit.
    other = [j for j in range(states.shape[1]) if j not in omit]
    c = np.unique(states[:, other], axis=0, return_inverse=True)[1].reshape(-1)
    E = w[:, None] * (c[:, None] == np.arange(c.max() + 1))
    return E / np.linalg.norm(E, axis=0)


def top(M):
    return float(np.linalg.svd(M, compute_uv=False)[0])


def verify(coupling, n=7):
    states = np.asarray(list(product([-1.0, 1.0], repeat=n)))
    w = np.exp(0.5 * coupling * np.sum(states * np.roll(states, 1, axis=1), axis=1))
    w /= np.linalg.norm(w)
    I = np.eye(len(w))

    def project(omit):
        E = keep(states, w, omit)
        return E @ E.T

    inside = set(range(1, n - 1))
    bd = (0, n - 1)
    P = project(inside)
    Q = [I - project({j}) for j in range(n)]
    B = sum(Q[j] for j in inside)
    assert np.linalg.norm(B @ P) < 1.0e-10
    rates, O = np.linalg.eigh(B + P)
    assert min(rates) > 1.0e-8
    H = keep(states, w, inside)
    A = H.T @ (Q[0] + Q[-1]) @ H
    values, U = np.linalg.eigh(A)
    act = values > 1.0e-10
    assert np.count_nonzero(act) == 3
    g = [(I - P) @ Q[j] @ H for j in bd]
    G = sum(g)
    assert np.linalg.norm(G @ U[:, ~act]) < 1.0e-10
    scale = U[:, act] / np.sqrt(values[act])
    for r in range(1, n - 1):
        # Count distances within the interior with each marked endpoint.
        patches = [set(range(1, 1 + r)), set(range(n - 1 - r, n - 1))]
        Ps = [project(d) for d in patches]
        for d, Pd, v in zip(patches, Ps, g):
            shell = {j for j in inside - d if j - 1 in d or j + 1 in d}
            assert np.linalg.norm((I - project(inside - shell)) @ (Pd @ v)) < 1.0e-9
        T = sum(Pd @ v for Pd, v in zip(Ps, g))
        R = sum((I - Pd) @ v for Pd, v in zip(Ps, g))
        assert np.linalg.norm(G - R - T) < 1.0e-10
        assert max(np.linalg.norm(P @ t) for t in [G, R, T]) < 1.0e-10
        mult = max(sum(j in d for d in patches) for j in inside)
        gamma = min(
            np.linalg.eigvalsh(sum(Q[j] for j in d) + Pd)[0]
            for d, Pd in zip(patches, Ps)
        )
        assert gamma > 0
        for s in [0.0, 0.25, 1.0, 4.0, 10.0]:
            W = np.sqrt(np.exp(-s * rates) / rates)[:, None] * O.T
            test = (mult / gamma) * A - (W @ R).T @ (W @ R)
            assert np.linalg.eigvalsh(test)[0] > -1.0e-9
            full, shell, rest = [top(W @ v @ scale) for v in (G, T, R)]
            assert abs(full - shell) <= rest + 1.0e-10
            assert rest**2 <= mult / gamma + 1.0e-9
            if r == n - 2:
                assert shell < 1.0e-9
            if s == 1.0:
                print(
                    f"{coupling:5.2f}  {r}  {mult}     {gamma:.6f}   {full**2:.6f}   {shell**2:.6f}   {rest**2:.6f}"
                )


if __name__ == "__main__":
    print("Seven binary spins. Values at s=1. Supremum for each term separately.")
    print("    J  r  m     gap        full       shell      residual")
    for coupling in [0, 0.15, 0.65, 1.2, 1.8]:
        verify(coupling)
    print("125 checks of both matrix bounds passed on the entire boundary test space.")
