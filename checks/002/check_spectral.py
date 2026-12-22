"""Two-point homogeneous space with interacting binary edge and auxiliary variables.

Use the entire 64-state space in square-root probability coordinates. The
resampling generator can propagate a test off the three transport edges.
"""

from itertools import product

import numpy as np


def check(coupling):
    states = np.array(list(product([-1.0, 1.0], repeat=6)))
    edges, aux = states[:, :3], states[:, 3:]
    mass = np.exp(coupling * (edges * aux).sum(axis=1))
    mass /= mass.sum()
    root_mass = np.sqrt(mass)
    eye = np.eye(len(mass))

    def project(omit):
        _, labels = np.unique(
            np.delete(states, omit, axis=1), axis=0, return_inverse=True
        )
        columns = root_mass[:, None] * (
            labels.reshape(-1, 1) == np.arange(labels.max() + 1)
        )
        columns /= np.linalg.norm(columns, axis=0)
        return columns @ columns.T

    Q = [eye - project([j]) for j in range(6)]
    B = sum(Q)
    rates, vectors = np.linalg.eigh(B)
    assert abs(rates[0]) < 1.0e-11 and rates[1] > 0

    # Haar-centred sign at one end times sign at the root. The conditional
    # average over m transport edges has norm tanh(coupling)**m.
    obs = np.cumprod(edges, axis=1)
    mult = np.diag(obs[:, -1])
    for group in ([0], [1], [2], [0, 1], [0, 2], [0, 1, 2]):
        P = project(group)
        product_P = eye.copy()
        for i in group:
            product_P = product_P @ (eye - Q[i])
        assert np.linalg.norm(product_P - P) < 1.0e-11
        assert np.linalg.eigvalsh(sum(Q[i] for i in group) - (eye - P))[0] > -1.0e-11
        assert (
            abs(np.linalg.norm(P @ mult @ P, ord=2) - np.tanh(coupling) ** len(group))
            < 1.0e-10
        )

    plus, minus = (obs == 1).all(axis=1), (obs == -1).all(axis=1)
    y = root_mass * (plus * mass[minus].sum() - minus * mass[plus].sum())
    y /= np.linalg.norm(y)
    assert abs(y @ root_mass) < 1.0e-12
    assert max(np.linalg.norm(q @ y) for q in Q[3:]) < 1.0e-11
    k = 3
    assert y @ B @ y <= k + 1.0e-12
    if coupling > 0:
        assert np.linalg.norm((eye - project([3, 4, 5])) @ (B @ y)) > 0.01

    # For the two-point action the empirical Lipschitz discrepancy is explicit.
    discrepancy = abs(1 + obs.sum(axis=1)) / 8
    bias = lambda f: (f * f) @ discrepancy
    assert abs(bias(y) - 0.375) < 1.0e-12
    # Stress test a lower cutoff than the sufficient one in the theorem.
    mask = rates <= k + 1.0e-11
    z = vectors[:, mask] @ (vectors[:, mask].T @ y)
    err = np.linalg.norm(y - z)
    assert err**2 <= (y @ B @ y) / k + 1.0e-12
    if coupling > 0:
        assert err > 0.01
    z /= np.linalg.norm(z)
    assert abs(z @ root_mass) < 1.0e-11
    assert abs(bias(z) - bias(y)) <= 4 * err + 1.0e-11 and bias(z) > 0.15
    for u in [0.0, 0.1, 1.0, 2.0]:
        coords = (vectors[:, mask].T @ z) * np.exp(0.5 * u * rates[mask])
        W = vectors[:, mask] @ coords
        F = vectors @ (np.exp(-0.5 * u * rates) * (vectors.T @ W))
        assert np.linalg.norm(F - z) < 1.0e-10
        log_fraction = -np.log(W @ W)
        assert -k * u - 1.0e-10 <= log_fraction <= -u * (z @ B @ z) + 1.0e-10
    print(f"{coupling:5.2f}   {y @ B @ y:.6f}      {err:.6f}      {bias(z):.6f}")


if __name__ == "__main__":
    print("Binary transport with three auxiliaries. Cutoff 3.")
    print("Tilt    initial rate  discarded L2  final bias")
    for tilt in [0.0, 0.15, 0.5, 1.0, 1.8]:
        check(tilt)
    print(
        "Conditional cancellation, joint projections, truncation and inverse evolution passed."
    )
