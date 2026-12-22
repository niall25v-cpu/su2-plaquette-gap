"""Recover relative signs from a continuous choice of Gram null vectors.
Smooth paths check the geometry only, not the probabilistic bracket identity.
"""

import numpy as np


def sample(t, reflect=False):
    A = np.eye(4, 5)
    A[:, 3] = [0.0, 0.0, np.cos(t), np.sin(t)]
    if reflect and t > 0:
        A[3, 3] *= -1.0
    A[:, 4] = [0.3 * np.sin(t), 0.4 * np.cos(t), -0.5, 1.0]
    A[:, 4] /= np.linalg.norm(A[:, 4])
    # Apply a time-dependent proper rotation to all five columns.
    for i, j, omega in [(1, 3, 1.0), (0, 1, 2.7), (0, 2, -0.3)]:
        c, s = np.cos(omega * t), np.sin(omega * t)
        A[[i, j], :] = np.array([[c, -s], [s, c]]) @ A[[i, j], :]
    return A


def lift(gram):
    val, vec = np.linalg.eigh(gram)
    assert np.max(abs(val[:, 0])) < 1.0e-12
    assert np.min(val[:, 1]) > 0.05
    u = vec[:, :, 0].copy()
    for j in range(1, len(u)):
        dot = u[j] @ u[j - 1]
        assert abs(dot) > 0.99
        if dot < 0:
            u[j] *= -1
    return u * np.sqrt(np.prod(val[:, 1:], axis=1))[:, None]


if __name__ == "__main__":
    t = np.linspace(-0.6, 0.6, 601)
    staple_grams, products = [], []
    for switch in [False, True]:
        A = np.stack([sample(x, switch) for x in t])
        G = A.transpose(0, 2, 1) @ A
        staple_grams.append(G[:, :4, :4])
        c = np.stack(
            [(-1) ** j * np.linalg.det(np.delete(A, j, axis=2)) for j in range(5)],
            axis=1,
        )
        assert np.max(abs(np.einsum("ijk,ik->ij", A, c))) < 1.0e-12
        recovered = lift(G)
        if recovered[0] @ c[0] < 0:
            recovered *= -1.0
        assert np.max(abs(recovered - c)) < 1.0e-12
        real_products = np.outer(c[:, -1], c[:, -1])
        observed = np.outer(recovered[:, -1], recovered[:, -1])
        assert np.max(abs(observed - real_products)) < 1.0e-12
        products.append(observed[0, -1])
        print(
            f"Reflected after zero {switch!r:5s}  D(start) D(end) = {observed[0, -1]: .9f}"
        )
    assert np.max(abs(staple_grams[0] - staple_grams[1])) < 1.0e-12
    assert products[0] < 0 and abs(sum(products)) < 1.0e-12
    print("Both trajectories have identical four-staple Grams to tolerance 1e-12.")
    print("All 601 x 601 determinant products on each path agree to tolerance 1e-12.")
