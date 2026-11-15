# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Endpoint determinant differences for a free AdS4 scalar.

Run: uv run research/ads4-boundary-f-inequality/work/gaussian-check.py
This is numerical illustration of the analytic sign proof, not a general test.
"""

import mpmath as mp

mp.mp.dps = 50


def derivative(nu):
    """Derivative of A(nu), with the removable singularity filled in."""
    if nu == mp.mpf("0.5"):
        return mp.mpf(1) / 12
    return mp.pi * nu * (1 - 4 * nu**2) * mp.tan(mp.pi * nu) / 24


def alternate_minus_standard(nu):
    nu = mp.mpf(nu)
    if not 0 <= nu <= 1:
        raise ValueError("Use the scalar unitary alternate window 0 <= nu <= 1.")
    points = [0, nu] if nu <= mp.mpf("0.5") else [0, mp.mpf("0.5"), nu]
    return mp.quad(derivative, points)


free_scalar = mp.log(2) / 8 - 3 * mp.zeta(3) / (16 * mp.pi**2)
print("nu | alternate -> standard | standard + local scalar -> alternate")
for nu in ["0.1", "0.25", "0.5", "0.75", "0.9", "1"]:
    difference = alternate_minus_standard(nu)
    print(nu, mp.nstr(difference, 25), mp.nstr(free_scalar - difference, 25), sep=" | ")
print("A(1/2) - zeta(3)/(8*pi^2):", mp.nstr(alternate_minus_standard("0.5") - mp.zeta(3) / (8 * mp.pi**2), 5))
print("A(1) - F_free_scalar:", mp.nstr(alternate_minus_standard("1") - free_scalar, 5))
