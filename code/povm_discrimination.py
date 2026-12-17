#!/usr/bin/env python3
"""Unambiguous discrimination of two non-orthogonal qubit states.

Used by Chapter 12 and Appendix C.  The POVM is the Ivanovic-Dieks-Peres one:
with s = |<psi_1|psi_2>|, put c = 1/(1+s) and
    E_1 = c (1 - |psi_2><psi_2|),  E_2 = c (1 - |psi_1><psi_1|),
    E_? = 1 - E_1 - E_2.
"""
import math

import numpy as np

I2 = np.eye(2, dtype=complex)


def state(theta_deg):
    t = math.radians(theta_deg)
    return np.array([math.cos(t / 2), math.sin(t / 2)], dtype=complex)


for theta in (90.0, 60.0, 30.0):
    psi1 = state(0.0)
    psi2 = state(theta)
    s = float(abs(np.vdot(psi1, psi2)))
    c = 1.0 / (1.0 + s)
    P1 = np.outer(psi1, psi1.conj())
    P2 = np.outer(psi2, psi2.conj())
    E1 = c * (I2 - P2)
    E2 = c * (I2 - P1)
    Eu = I2 - E1 - E2
    print("overlap s = %.6f" % s)
    print("  POVM sums to the identity: %s"
          % np.allclose(E1 + E2 + Eu, I2, atol=1e-12))
    print("  E_? is positive: %s" % (np.linalg.eigvalsh(Eu).min() > -1e-12))
    print("  outcome 1 on psi_2: %.6f" % float(abs(psi2.conj() @ E1 @ psi2)))
    print("  outcome 1 on psi_1: %.6f  (equals 1-s = %.6f)"
          % (float(np.real(psi1.conj() @ E1 @ psi1)), 1 - s))
