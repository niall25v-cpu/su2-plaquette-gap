"""Finite, independent checks for the Wilson interference estimates.

Run from the project root with Python 3.12 and SymPy. This tests conventions,
incidence counts and constants. It cannot certify the operator arguments.
"""
from fractions import Fraction as F
from itertools import combinations, product

import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def neighbourhoods():
    for m in (7, 8, 9, 10, 13):
        def neighbours(x):
            return {tuple((v + (i == j) * s) % m for i, v in enumerate(x))
                    for j in range(3) for s in (-1, 1)}

        x = (0, 0, 0)
        star = neighbours(x)
        assert all(not (neighbours(a) & star) for a in star)
        # Translation puts the first charge at the origin.
        for y in product(range(m), repeat=3):
            if y == x:
                continue
            distance = sum(min(i, m-i) for i in y)
            second = neighbours(y)
            private = (star ^ second) - {x, y}
            shared = star & second
            degree = max(len(neighbours(a) & private) for a in private)
            if distance == 1:
                assert len(private) == 10 and not shared
                assert degree == 1
            elif distance == 2:
                assert 1 <= len(shared) <= 2 and degree == 0
            elif distance == 3:
                assert not shared and degree <= 2
            else:
                assert not shared and degree == 0
        # Positive links and positive plaquettes, orientation suppressed.
        incident = {}
        for a in product(range(m), repeat=3):
            for i, j in combinations(range(3), 2):
                def step(k):
                    return tuple((b+(c == k)) % m for c, b in enumerate(a))
                face = {(a, i), (a, j), (step(i), j), (step(j), i)}
                for e in face:
                    incident.setdefault(e, []).append(face)
        for e, faces in incident.items():
            assert len(faces) == 4 and len(set.union(*faces) - {e}) == 12
    print("M = 7, 8, 9, 10, 13. All charge separations and Wilson row counts passed.")


def quaternion_derivatives():
    # Ordered link reversal is absorbed by choosing the common link first.
    s, x, y, z, t, a, b, c = sp.symbols("s x y z t a b c")
    p, q = sp.Matrix([x, y, z]), sp.Matrix([a, b, c])
    cross = p.cross(q)
    reading = 2 * cross.dot(cross)
    coords = (s, x, y, z, t, a, b, c)
    grad = sp.Matrix([reading.diff(k) for k in coords])
    hess = sp.hessian(reading, coords)
    axes = sp.eye(3).columnspace()
    zero = sp.zeros(4, 1)

    def velocity(r, v, u):
        return sp.Matrix([-u.dot(v), *(r*u + u.cross(v))])/2

    def laplacian(left, right):
        acc = -sp.Matrix([k if active else 0 for k, active in
                         zip(coords, [left]*4 + [right]*4)])/4
        result = 3 * grad.dot(acc)
        for u in axes:
            vel = (velocity(s, p, u) if left else zero).col_join(
                velocity(t, q, u) if right else zero)
            result += vel.dot(hess * vel)
        return sp.expand(result)

    sp2, tq2 = p.dot(p), q.dot(q)
    delta = (s*t+p.dot(q))
    def reduce_unit(poly):
        return sp.expand(sp.expand(poly).subs({s**2: 1-sp2, t**2: 1-tq2}))

    assert reduce_unit(reading-2*(1-delta**2-s**2-t**2+2*s*t*delta)) == 0
    for lp, rp, weight in ((True, True, 1-delta**2),
                           (True, False, tq2), (False, True, sp2)):
        assert reduce_unit(laplacian(lp, rp) + 2*reading - 2*weight) == 0
        sq = 0
        for u in axes:
            vel = (velocity(s, p, u) if lp else zero).col_join(
                velocity(t, q, u) if rp else zero)
            sq += grad.dot(vel)**2
        assert reduce_unit(sq - reading*(2*weight-reading)) == 0
    print("Shared and private link Laplacians passed exact quaternion differentiation.")


def corners():
    t = sp.symbols("t")
    for a, b, c in product([2, 3], repeat=3):
        mat = sp.Matrix([[6, a, b], [a, 6, c], [b, c, 6]])
        special = (a, b, c).count(3) == 2
        shift = 7 - sp.sqrt(19) if special else 3
        assert (mat-shift*sp.eye(3)).is_positive_semidefinite
        for i, j in combinations(range(3), 2):
            assert any((k, (a, b, c)[i], (a, b, c)[j]).count(3) != 2 for k in (2, 3))
    for sign in (-1, 1):
        A = sign*(1+2*t)
        s = sign*(2*t*t-1)
        defect = sp.factor(10*(3-A) - 5*(2-2*t) - 2*(1-s) - s*(2-2*t))
        assert sp.expand(defect - (4*(1-t)**2*(t+2) if sign == 1
                                  else 4*(1+t)*(-t**2+t+7))) == 0
    print("All eight corner matrices and both transverse signs passed.")


def constants():
    l, s, r = F(1, 24), F(1, 26), F(1, 21)
    assert 3*s == 2*l + 20*l*s
    products = (l+r)**2 - l*l/12 + 2*(l+r)*(l/3+r/2)
    margin = 9*r/8 - 3*products - 6*l*s
    assert margin == F(409, 1467648)
    response = 5*l/3 + 2*r
    assert response == F(83, 504)
    assert F(7, 18)-response == F(113, 504) > F(2, 9)
    assert 2*(512-1)*F(6, 5)/(3*(2*512+1)) > F(7, 18)
    print(f"Boundary margin {margin}. Response {response}. Conditional lower bound 113/504.")


if __name__ == "__main__":
    neighbourhoods()
    quaternion_derivatives()
    corners()
    constants()
