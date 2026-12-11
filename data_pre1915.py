"""Observations. Only PRE_1915 enters the fit. HOLDOUT is used afterwards, one at a time.

Pre-1915 perihelion anomalies: Newcomb (1895), "The Elements of the Four Inner Planets and
the Fundamental Constants of Astronomy", Suppl. American Ephemeris. Values are e*dpi/dt,
arcsec per Julian century, as tabulated (via Freundlich) in Einstein, "Erklaerung der
Perihelbewegung des Merkur aus der allgemeinen Relativitaetstheorie", Sitzungsber. Preuss.
Akad. Wiss. 1915, 831-839. These are the exact numbers Einstein had in November 1915.
"""
GM_SUN_C2 = 1476.6250        # m, GM_sun / c^2
AU = 1.495978707e11          # m
R_SUN = 6.957e8              # m
ARCSEC = 206264.806247
CENTURY_DAYS = 36525.0

# name: a [AU], e, sidereal period [days], observed e*dpi [arcsec/cy], 1-sigma
PRE_1915 = {
    "Mercury": (0.387098, 0.205630, 87.9691, 8.48, 0.43),
    "Venus":   (0.723332, 0.006773, 224.701, -0.05, 0.25),
    "Earth":   (1.000001, 0.016709, 365.256, 0.10, 0.13),
    "Mars":    (1.523679, 0.093405, 686.980, 0.75, 0.35),
}

# Pre-1915 laws used as PRIORS (structure, not data):
#   Eotvos (1889; 1906-09 campaign): universality of free fall to ~1e-8  -> gravity = metric
#   Michelson-Morley 1887 / Einstein 1905: Lorentz invariance            -> Minkowski at infinity
#   Kepler/Newton: inverse-square at first order (g00 coefficient of U is -2, fixed)
# Left open: gamma (space curvature per unit mass), beta (nonlinearity of g00).

# Held-out, post-1915, never seen by the pre-1915 fit:
HOLDOUT = {
    # Dyson, Eddington & Davidson, Phil. Trans. R. Soc. A 220 (1920) 291: deflection at solar limb, arcsec
    "1919 Sobral (4-inch)": ("deflection", 1.98, 0.12),
    "1919 Principe":        ("deflection", 1.61, 0.30),
    # Bertotti, Iess & Tortora, Nature 425 (2003) 374: Cassini Shapiro delay, gamma - 1
    "2003 Cassini":         ("gamma_minus_1", 2.1e-5, 2.3e-5),
}
