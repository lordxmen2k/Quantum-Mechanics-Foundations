#!/usr/bin/env python3
"""What cloning would require of the inner product, and what a basis copy does.

Used by Chapter 24 and Appendix C.
"""
import numpy as np

for theta in (90.0, 60.0, 30.0):
    s = np.cos(np.radians(theta) / 2)
    print("overlap %.6f: cloning would need %.6f = %.6f" % (s, s, s * s))

CNOT = np.array([[1, 0, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 1],
                 [0, 0, 1, 0]], dtype=float)
zero = np.array([1, 0], dtype=float)
one = np.array([0, 1], dtype=float)
for name, psi in (("|0>", zero), ("|1>", one)):
    out = CNOT @ np.kron(psi, zero)
    print("basis copy of %s: |psi>|psi> reproduced: %s"
          % (name, np.allclose(out, np.kron(psi, psi))))

plus = np.array([1, 1], dtype=float) / np.sqrt(2)
out = CNOT @ np.kron(plus, zero)
want = np.kron(plus, plus)
print("basis copy applied to |+>: distance from |+>|+> = %.6f"
      % float(np.linalg.norm(out - want)))
