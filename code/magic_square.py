#!/usr/bin/env python3
"""The Mermin-Peres square: the nine operators and the six context products.

Used by Chapter 27 and Appendix C.
"""
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

square = [[np.kron(X, I), np.kron(I, X), np.kron(X, X)],
          [np.kron(I, Y), np.kron(Y, I), np.kron(Y, Y)],
          [np.kron(X, Y), np.kron(Y, X), np.kron(Z, Z)]]
labels = [["X x I", "I x X", "X x X"],
          ["I x Y", "Y x I", "Y x Y"],
          ["X x Y", "Y x X", "Z x Z"]]

I4 = np.eye(4, dtype=complex)


def commutes(A, B):
    return np.allclose(A @ B, B @ A)


print("commutation inside the six contexts:")
for r in range(3):
    print("  row %d (%s, %s, %s): all commute = %s"
          % (r + 1, labels[r][0], labels[r][1], labels[r][2],
             commutes(square[r][0], square[r][1])
             and commutes(square[r][1], square[r][2])
             and commutes(square[r][0], square[r][2])))
for c in range(3):
    print("  column %d: all commute = %s"
          % (c + 1, commutes(square[0][c], square[1][c])
             and commutes(square[1][c], square[2][c])
             and commutes(square[0][c], square[2][c])))

print("products along the six contexts:")
for r in range(3):
    P = square[r][0] @ square[r][1] @ square[r][2]
    print("  row %d: product = %s" % (r + 1, "I" if np.allclose(P, I4) else "-I"))
for c in range(3):
    P = square[0][c] @ square[1][c] @ square[2][c]
    print("  column %d: product = %s" % (c + 1, "I" if np.allclose(P, I4) else "-I"))

signs = []
for r in range(3):
    P = square[r][0] @ square[r][1] @ square[r][2]
    signs.append(1 if np.allclose(P, I4) else -1)
for c in range(3):
    P = square[0][c] @ square[1][c] @ square[2][c]
    signs.append(1 if np.allclose(P, I4) else -1)
print("product of the six context signs = %+d" % int(np.prod(signs)))
print("each of the nine appears in exactly two contexts, so the value")
print("assignments force the product to be +1: contradiction = %s"
      % (int(np.prod(signs)) == -1))
