# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Compare canonical angular entropy with the scalar endpoint formula.

Run: uv run research/ads4-boundary-f-inequality/work/scalar-entropy-check.py
"""

import mpmath as mp

mp.mp.dps = 40


def density(omega, nu):
    if nu == mp.mpf("0.5"):
        if omega == 0:
            return 1 / (4 * mp.pi**2)
        return omega * mp.coth(mp.pi * omega) / (4 * mp.pi)
    x = 2 * mp.pi * omega
    return (
        2 * nu * omega * mp.sinh(x)
        + (omega**2 + mp.mpf("0.25") - nu**2) * mp.sin(2 * mp.pi * nu)
    ) / (4 * mp.pi * (mp.cosh(x) + mp.cos(2 * mp.pi * nu)))


def bose_entropy(omega):
    x = 2 * mp.pi * omega
    return x / mp.expm1(x) - mp.log(-mp.expm1(-x))


def aprime(nu):
    if nu == mp.mpf("0.5"):
        return mp.mpf(1) / 12
    return mp.pi * nu * (1 - 4 * nu**2) * mp.tan(mp.pi * nu) / 24


print("nu | canonical entropy finite part | endpoint expression | difference")
for raw_nu in ["0.1", "0.25", "0.5", "0.75", "0.9"]:
    nu = mp.mpf(raw_nu)
    # The upper limit 20 makes the omitted thermal tail exponentially small.
    canonical = -2 * mp.pi * mp.quad(
        lambda omega: density(omega, nu) * bose_entropy(omega),
        [0, mp.mpf("0.25"), mp.mpf("0.5"), 1, 3, 8, 20],
    )
    points = [0, nu] if nu <= mp.mpf("0.5") else [0, mp.mpf("0.5"), nu]
    a = mp.quad(aprime, points)
    expected = -a + (nu**2 - mp.mpf("2.25")) * aprime(nu) / (4 * nu)
    print(raw_nu, mp.nstr(canonical, 25), mp.nstr(expected, 25), mp.nstr(canonical - expected, 5), sep=" | ")
