"""Geodesic solver for the static, spherically symmetric metric family left open by
pre-1915 physics (equivalence principle -> metric theory, special relativity ->
Minkowski at infinity, Newton/Kepler -> 1/r potential at first order):

    ds^2 = -A(r) c^2 dt^2 + B(r) (dr^2 + r^2 dOmega^2)      (isotropic coordinates)
    A(r) = 1 - 2U + 2*beta*U^2,   B(r) = 1 + 2*gamma*U,     U = GM/(c^2 r)

gamma and beta are the two coefficients nothing before 1915 fixed. Units: GM/c^2 = 1.
Orbits and light rays are integrated numerically from the geodesic equations
(mpmath, 50 digits), so no perihelion or deflection formula is used anywhere.
"""
import mpmath as mp

mp.mp.dps = 60


def _AB(u, gamma, beta):
    return 1 - 2 * u + 2 * beta * u * u, 1 + 2 * gamma * u


def perihelion_shift(a, e, gamma, beta):
    """Perihelion advance per orbit (radians) of a bound timelike geodesic whose
    coordinate turning points are a(1-e) and a(1+e)."""
    a, e, g, b = mp.mpf(a), mp.mpf(e), mp.mpf(gamma), mp.mpf(beta)
    p = a * (1 - e * e)
    up, ua = (1 + e) / p, (1 - e) / p
    Ap, Bp = _AB(up, g, b)
    Aa, Ba = _AB(ua, g, b)
    # turning points: E^2/A - L^2 u^2/B - 1 = 0 at up and ua  -> solve for E^2, L^2
    M = mp.matrix([[1 / Ap, -up * up / Bp], [1 / Aa, -ua * ua / Ba]])
    E2, L2 = mp.lu_solve(M, mp.matrix([1, 1]))
    L = mp.sqrt(L2)

    def integrand(chi):
        u = (1 + e * mp.cos(chi)) / p
        A, B = _AB(u, g, b)
        F = E2 / A - L2 * u * u / B - 1
        # dphi = L du / sqrt(B F); du = -(e/p) sin(chi) dchi
        return L * (e / p) * mp.sin(chi) / mp.sqrt(B * F)

    total = 2 * mp.quad(integrand, [0, mp.pi / 2, mp.pi], method="gauss-legendre")
    return float(total - 2 * mp.pi)


def light_deflection(r0, gamma, beta):
    """Total deflection (radians) of a null geodesic with closest approach r0."""
    r0, g, b = mp.mpf(r0), mp.mpf(gamma), mp.mpf(beta)
    u0 = 1 / r0
    A0, B0 = _AB(u0, g, b)
    inv_b2 = A0 * u0 * u0 / B0  # 1/b^2 (b = L/E) from du/dphi = 0 at u0

    def integrand(t):  # u = u0 sin(t), t in (0, pi/2)
        u = u0 * mp.sin(t)
        A, B = _AB(u, g, b)
        F = inv_b2 * B / A - u * u
        return u0 * mp.cos(t) / mp.sqrt(F)

    # null: (du/dphi)^2 = B/(A b^2) - u^2  (from -A tdot^2 + B(rdot^2 + r^2 phidot^2) = 0)
    total = 2 * mp.quad(integrand, [0, mp.pi / 4, mp.pi / 2], method="gauss-legendre")
    return float(total - mp.pi)
