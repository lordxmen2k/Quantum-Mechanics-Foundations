#!/usr/bin/env python3
"""A collision model: the decay of the off-diagonal element.

Used by Chapter 21 and Appendix C.
"""
import math


def after_collisions(c, n):
    return c ** n


for c in (0.9, 0.99):
    for n in (10, 100, 1000, 10000):
        print("c = %.2f, N = %5d: off-diagonal factor = %.6e" % (c, n, after_collisions(c, n)))
    n_target = math.log(1e-3) / math.log(c)
    print("c = %.2f: N for a factor of 1e-3 is %.1f" % (c, n_target))

gamma = 0.5
for t in (1.0, 2.0, 5.0):
    print("dephasing gamma = %.1f, t = %.1f: exp(-gamma t) = %.6f"
          % (gamma, t, math.exp(-gamma * t)))
