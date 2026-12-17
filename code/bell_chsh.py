#!/usr/bin/env python3
"""CHSH: the singlet value, the Tsirelson bound, and the best local value.

Used by Chapter 26 and Appendix C.
"""
import itertools
import math

import numpy as np

I2 = np.eye(2)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)

singlet = np.array([0, 1, -1, 0], dtype=complex) / math.sqrt(2)


def sigma_at(theta_deg):
    t = math.radians(theta_deg)
    return math.cos(t) * sz + math.sin(t) * sx


def correlation(a_deg, b_deg):
    A = sigma_at(a_deg)
    B = sigma_at(b_deg)
    return float(np.real(singlet.conj() @ np.kron(A, B) @ singlet))


a, a2, b, b2 = 0.0, 90.0, 45.0, 135.0
S = (correlation(a, b) - correlation(a, b2)
     + correlation(a2, b) + correlation(a2, b2))

print("singlet CHSH, settings a=0, a'=90, b=45, b'=135 degrees")
print("E(a,b)  = %.6f" % correlation(a, b))
print("E(a,b') = %.6f" % correlation(a, b2))
print("E(a',b) = %.6f" % correlation(a2, b))
print("E(a',b')= %.6f" % correlation(a2, b2))
print("S       = %.6f" % S)
print("|S|     = %.6f" % abs(S))
print("2*sqrt(2) = %.6f" % (2 * math.sqrt(2)))

best = 0.0
for vals in itertools.product([1, -1], repeat=4):
    av, av2, bv, bv2 = vals
    s = av * (bv - bv2) + av2 * (bv + bv2)
    best = max(best, abs(s))
print("largest |S| over the 16 deterministic assignments = %d" % best)
