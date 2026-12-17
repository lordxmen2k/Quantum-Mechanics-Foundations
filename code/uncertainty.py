#!/usr/bin/env python3
"""Robertson's inequality for sigma_x and sigma_z in four states.

Used by Chapter 11 and Appendix C.
"""
import cmath
import math

import numpy as np

sx = np.array([[0, 1], [1, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
zero = np.array([1, 0], dtype=complex)
plus = np.array([1, 1], dtype=complex) / math.sqrt(2)
plus_i = np.array([1, 1j], dtype=complex) / math.sqrt(2)
generic = np.array([math.cos(math.pi / 5),
                    cmath.exp(1j * math.pi / 3) * math.sin(math.pi / 5)],
                   dtype=complex)


def spread(A, psi):
    mean = float(np.real(psi.conj() @ A @ psi))
    A2 = A @ A
    return math.sqrt(max(float(np.real(psi.conj() @ A2 @ psi)) - mean ** 2, 0.0))


for name, psi in (("|0>", zero), ("|+>", plus), ("|+i>", plus_i), ("generic", generic)):
    dx = spread(sx, psi)
    dz = spread(sz, psi)
    comm = float(np.abs(np.vdot(psi, (sx @ sz - sz @ sx) @ psi)))
    bound = comm / 2
    print("state %-8s Delta sigma_x = %.6f, Delta sigma_z = %.6f" % (name, dx, dz))
    print("          product = %.6f, Robertson bound = %.6f, holds: %s"
          % (dx * dz, bound, dx * dz >= bound - 1e-9))
