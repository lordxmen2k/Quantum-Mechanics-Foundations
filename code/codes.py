#!/usr/bin/env python3
"""The three-qubit bit-flip code: error spaces, syndromes, correctability.

Used by Chapter 25 and Appendix C.
"""
import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=float)
Z = np.array([[1, 0], [0, -1]], dtype=float)


def op(a, b, c):
    return np.kron(np.kron(a, b), c)


zero_L = np.array([1, 0, 0, 0, 0, 0, 0, 0], dtype=float)
one_L = np.array([0, 0, 0, 0, 0, 0, 0, 1], dtype=float)

errors = {
    "no error": op(I, I, I),
    "X on 1": op(X, I, I),
    "X on 2": op(I, X, I),
    "X on 3": op(I, I, X),
}

print("the four error spaces are mutually orthogonal:")
names = list(errors)
vecs = {}
for name in names:
    vecs[name] = (errors[name] @ zero_L, errors[name] @ one_L)
ok = True
for i, a in enumerate(names):
    for b in names[i + 1:]:
        for va in vecs[a]:
            for vb in vecs[b]:
                if abs(float(va @ vb)) > 1e-9:
                    ok = False
print("  pairwise orthogonal: %s" % ok)

print("each error space is orthogonal to the code space:")
for name in names[1:]:
    za, oa = vecs[name]
    print("  %-7s <0_L|E|0_L> = %.6f, <1_L|E|1_L> = %.6f, <0_L|E|1_L> = %.6f"
          % (name, float(zero_L @ za), float(one_L @ oa), float(zero_L @ oa)))

P = np.outer(zero_L, zero_L) + np.outer(one_L, one_L)
kl = True
for a in names:
    for b in names:
        M = P @ errors[a].T @ errors[b] @ P
        cval = M[0, 0]
        if not np.allclose(M, cval * P, atol=1e-9):
            kl = False
print("Knill-Laflamme conditions hold for all pairs of the four errors: %s" % kl)

Za = op(Z, Z, I)
Zb = op(I, Z, Z)
for name, v in (("0_L", zero_L), ("1_L", one_L)):
    print("syndrome of %s: (Z1Z2, Z2Z3) = (%+d, %+d)"
          % (name, int(v @ Za @ v), int(v @ Zb @ v)))
for name in names[1:]:
    v = errors[name] @ zero_L
    print("syndrome after %-7s: (Z1Z2, Z2Z3) = (%+d, %+d)"
          % (name, int(v @ Za @ v), int(v @ Zb @ v)))
