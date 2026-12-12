# /// script
# requires-python = ">=3.10"
# dependencies = ["mpmath==1.3.0"]
# ///
"""Quadrature and finite-dimensional checks of the conventions in the article."""

import mpmath as mp

mp.mp.dps = 42
pi = mp.pi
half = mp.mpf("0.5")
tolerance = mp.mpf("1e-25")


def close(label, left, right):
    if abs(left - right) > tolerance * max(1, abs(left), abs(right)):
        raise ArithmeticError(f"{label} failed with {mp.nstr(left - right, 12)}")


def determinant_derivative(nu):
    if nu == half:
        return mp.mpf(1) / 12
    # Center the removable singularity for quadrature very close to 1/2.
    if abs(nu - half) < mp.mpf("0.1"):
        x = nu - half
        return pi * nu * x * (1 + x) / (6 * mp.tan(pi * x))
    return pi * nu * (1 - 4 * nu**2) * mp.tan(pi * nu) / 24


def determinant(nu):
    points = [0, nu] if nu <= half else [0, half, nu]
    return mp.quad(determinant_derivative, points)


def radial_density(k, omega, nu):
    a = mp.cos(pi * nu)
    return mp.sin(pi * nu) * sum(
        1 / (mp.cosh(pi * (k + sign * omega)) + a) for sign in [-1, 1]
    ) / 2


def transverse_density(omega, nu):
    if nu == half:
        return omega * mp.coth(pi * omega) / (4 * pi) if omega else 1 / (4 * pi**2)
    x = 2 * pi * omega
    return (
        2 * nu * omega * mp.sinh(x)
        + (omega**2 + half**2 - nu**2) * mp.sin(2 * pi * nu)
    ) / (4 * pi * (mp.cosh(x) + mp.cos(2 * pi * nu)))


def bose_entropy(omega):
    x = 2 * pi * omega
    return x / mp.expm1(x) - mp.log(-mp.expm1(-x))


def scalar_check(nu):
    k, p, omega = map(mp.mpf, ("0.8", "0.75", "0.62"))
    shift = mp.quad(
        lambda w: radial_density(k, w, nu) / (p**2 + w**2),
        [0, k, 2, 6, 16, mp.inf],
    )
    resolvent = mp.re(
        mp.digamma((1 + nu + p + 1j * k) / 2)
        - mp.digamma((1 - nu + p + 1j * k) / 2)
    ) / (2 * p)
    close("resolvent", shift, resolvent)
    convolution = mp.quad(
        lambda q: q * mp.tanh(pi * q) * radial_density(q, omega, nu) / (2 * pi),
        [0, omega, 2, 6, 16, mp.inf],
    )
    close("convolution", convolution, transverse_density(omega, nu))
    entropy = -2 * pi * mp.quad(
        lambda w: transverse_density(w, nu) * bose_entropy(w),
        [0, mp.mpf("0.25"), half, 1, 3, 8, mp.inf],
    )
    drop = determinant(nu)
    if drop <= 0:
        raise ArithmeticError("Nonpositive scalar drop")
    energy = (nu**2 - mp.mpf("2.25")) * determinant_derivative(nu) / (4 * nu)
    close("thermal entropy", entropy, energy - drop)
    return drop, entropy, energy


def bulk_check():
    # A profile with a divergent bare integral at the lower endpoint.
    def profile(z):
        return mp.sqrt(z) / (1 + mp.sqrt(z))

    def derivative(z):
        return 1 / (2 * mp.sqrt(z) * (1 + mp.sqrt(z)) ** 2)

    cutoff = mp.mpf("0.002")
    volume = 4 * pi**2 / 3

    def energy(r):
        return volume / (2 * r) * mp.quad(
            lambda z: derivative(z) * (r - z) ** 2 / z, [cutoff, r]
        )

    def projected(r):
        return -volume / r * mp.quad(lambda z: profile(z) - profile(cutoff), [cutoff, r])

    radius = mp.mpf("3.4")
    close("bulk average", energy(radius) - radius * mp.diff(energy, radius), projected(radius))
    primitive = lambda z: z - 2 * mp.sqrt(z) + 2 * mp.log1p(mp.sqrt(z))
    offset = primitive(cutoff)
    mean = lambda r: (primitive(r) - offset - (r - cutoff) * profile(cutoff)) / r
    close(
        "two radii",
        2 * energy(radius) - energy(2 * radius),
        -2 * radius * volume * mp.quad(lambda r: mean(r) / r**2, [radius, 2 * radius]),
    )


def sector_check():
    weights = [2, 3, 5]
    p = list(map(mp.mpf, ("0.45", "0.35", "0.20")))
    q = list(map(mp.mpf, ("0.10", "0.25", "0.65")))
    t = mp.mpf("0.17")
    dext = mp.mpf(0)
    tilted = mp.mpf(0)
    for x, y, d in zip(p, q, weights):
        for _ in range(d):
            dext += x / d * (mp.log(x / d) - mp.log(y / d))
            tilted += (x / d) ** (1 + t) * mp.exp(t * mp.log(d))
    close("edge cancellation", dext, sum(x * mp.log(x / y) for x, y in zip(p, q)))
    close("central trace convention", tilted, sum(x ** (1 + t) for x in p))


def main():
    sector_check()
    bulk_check()
    close("conformal point", determinant(half), mp.zeta(3) / (8 * pi**2))
    print("nu       F_minus - F_plus     S_minus - S_plus     E_minus - E_plus")
    for raw in ("0.1", "0.25", "0.5", "0.75", "0.9"):
        values = scalar_check(mp.mpf(raw))
        print(f"{raw:5}", *(mp.nstr(x, 14).rjust(20) for x in values))
    print("All numerical comparisons passed at the stated tolerance.")


if __name__ == "__main__":
    main()
