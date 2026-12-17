#!/usr/bin/env python3
"""Von Neumann entropy of a Bell pair and of its parts.

Used by Chapters 14 and 22 and Appendix C.
"""
import numpy as np


def vn_entropy(rho):
    ev = np.linalg.eigvalsh(rho)
    ev = ev[ev > 1e-12]
    return float(-np.sum(ev * np.log2(ev)))


phi_plus = np.array([1, 0, 0, 1], dtype=float) / np.sqrt(2)
rho_ab = np.outer(phi_plus, phi_plus)

# partial trace over the second qubit
rho_a = np.zeros((2, 2))
for i in range(2):
    for j in range(2):
        rho_a[i, j] = rho_ab[2 * i, 2 * j] + rho_ab[2 * i + 1, 2 * j + 1]

print("|Phi+>: S(AB) = %.6f bits" % vn_entropy(rho_ab))
print("reduction S(A) = S(B) = %.6f bits" % vn_entropy(rho_a))
print("purity Tr(rho_A^2) = %.6f" % float(np.real(np.trace(rho_a @ rho_a))))
print("mutual information I(A:B) = %.6f bits"
      % (2 * vn_entropy(rho_a) - vn_entropy(rho_ab)))
print("conditional entropy S(A|B) = %.6f bits"
      % (vn_entropy(rho_ab) - vn_entropy(rho_a)))

p = 0.25
classical = np.diag([p, 1 - p])
print("S of diag(%.2f, %.2f) = %.6f bits" % (p, 1 - p, vn_entropy(classical)))
