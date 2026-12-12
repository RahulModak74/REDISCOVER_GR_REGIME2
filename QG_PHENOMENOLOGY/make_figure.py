"""Figure for the QG family map. Reads results.json (run qg_family.py first)."""
import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from bounds import BOUNDS, E_PL_GEV
NU = BOUNDS["nu_decoherence"]; NS = sorted(NU["gamma90_eV"])
def log10_zeta_max(nu):            # same arithmetic as qg_family.py: IceCube limit / natural rate at E0 = 1 TeV
    n = min(nu, 2.0)
    lim = np.interp(n, NS, [np.log10(NU["gamma90_eV"][k] * 1e-9) for k in NS])
    return float(lim - (np.log10(E_PL_GEV) + n * np.log10(NU["E0_GeV"] / E_PL_GEV)))
R = json.load(open("results.json")); F = R["family_map"]
MAR, AMB, GRY, INK = "#8b1a2b", "#e3a33f", "#9a9a9a", "#222"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(2, 2, figsize=(14.5, 8.8), gridspec_kw={"width_ratios": [1.25, 1]})

# (a) room left for each coefficient, in decades, relative to a natural (coefficient = 1) member
rows = [("Non-commutativity, canonical θ (clocks)", F["non_commutativity_canonical"]["decades_of_room_above_natural"]),
        ("Quadratic dispersion ξ₂ (GRB timing)", F["quadratic_dispersion"]["decades_of_room_above_natural"]),
        ("Linear dispersion, κ-type ξ₁ (GRB timing)", -F["linear_dispersion"]["kappa_decades_below_natural"]),
        ("Linear dispersion, birefringent ξ₁ (GRB polarization)", -F["linear_dispersion"]["EFT_decades_below_natural"]),
        ("Decoherence ζ, Gaussian discreteness ν ≥ 2 (IceCube)", [r for r in F["decoherence_zeta_max_by_nu"] if r["nu"] == 2.0][0]["log10_zeta_max"]),
        ("Decoherence ζ, heavy-tail ν = 0.8, the book's choice (IceCube)", [r for r in F["decoherence_zeta_max_by_nu"] if r["nu"] == 0.8][0]["log10_zeta_max"])]
a = ax[0, 0]
for i, (lab, v) in enumerate(rows[::-1]):
    a.barh(i, v, color=GRY if v > 0 else MAR, height=0.6)
    a.text(v + (0.8 if v > 0 else -0.8), i, f"{v:+.1f}", va="center", ha="left" if v > 0 else "right", fontsize=8.5, color=INK)
a.set_yticks(range(len(rows))); a.set_yticklabels([r[0] for r in rows[::-1]], fontsize=8.3)
a.axvline(0, color=INK, lw=1); a.set_xlim(-40, 40)
a.set_xlabel("decades of room (+) or suppression needed (−), vs a natural member")
a.set_title("(a) The family today: where the published bounds bite", loc="left", fontsize=10.5)

# (b) largest decoherence coefficient allowed, as a function of the discreteness tail nu
nu = np.linspace(0.3, 4, 300); z = [log10_zeta_max(v) for v in nu]
a = ax[0, 1]
a.plot(nu, z, color=MAR, lw=2)
a.fill_between(nu, z, -45, color=MAR, alpha=0.08)
a.axhline(0, color=GRY, ls="--", lw=1); a.text(3.95, 0.8, "natural member (ζ = 1)", ha="right", fontsize=8.5, color="#555")
z08 = log10_zeta_max(0.8); a.plot([0.8], [z08], "o", color=MAR, ms=7)
a.annotate(f"ν = 0.8 (Edition 3, prior C6)\nζ ≤ 10^{z08:.1f}", (0.8, z08), (1.15, -40), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=INK))
a.annotate("ν ≥ 2: Gaussian tail\nζ ≤ 10^-14.1", (3, log10_zeta_max(3)), (2.4, -6), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=INK))
a.set_xlabel("ν, tail of the discreteness prior (smaller = heavier tail)"); a.set_ylabel("log₁₀ largest ζ allowed")
a.set_ylim(-45, 5); a.set_title("(b) Decoherence: allowed members lie below the line", loc="left", fontsize=10.5)

# (c) expected information from the next decade of sensitivity (k = 10), bars = naturalness prior s = 10,
#     whiskers = range over the four priors
EX = [("nu_decoherence_two_energy", "Neutrino coherence, 10 + 100 TeV"), ("nu_decoherence", "Neutrino coherence, one energy band"),
      ("grb_tof_linear", "GRB photon timing, linear term"), ("grb_polarization", "GRB polarization"),
      ("grb_tof_quadratic", "GRB photon timing, quadratic term"), ("clock_noncommutative", "Atomic clocks (θ)")]
P = R["posterior"]; key = "bits_all_PCE_lower_bound"
a = ax[1, 0]
for i, (e, lab) in enumerate(EX[::-1]):
    vals = [max(P[p]["experiment_ranking"]["k=10"][e][key], 0) for p in P]
    mid = max(P["nat=10"]["experiment_ranking"]["k=10"][e][key], 0)
    a.barh(i, mid, color=AMB if e.startswith("nu") else GRY, height=0.6)
    a.plot([min(vals), max(vals)], [i, i], color=INK, lw=1.2); a.plot([min(vals)] * 2, [i - .15, i + .15], color=INK, lw=1.2); a.plot([max(vals)] * 2, [i - .15, i + .15], color=INK, lw=1.2)
a.set_yticks(range(len(EX))); a.set_yticklabels([l for _, l in EX[::-1]], fontsize=8.5)
a.set_xlabel("expected information gain, bits (one more decade of sensitivity)")
a.set_title("(c) Which observation splits the family best", loc="left", fontsize=10.5)

# (d) the discriminating observable: damping at 100 TeV divided by damping at 10 TeV = 10^n_D
a = ax[1, 1]
nD = np.minimum(nu, 2); a.plot(nu, 10 ** nD, color=MAR, lw=2)
for v, t, dx, f in ((0.8, "ν = 0.8 → 6.3×", 0.12, 1.0), (1.0, "ν = 1 → 10×", -0.62, 1.25), (3.0, "Gaussian (ν ≥ 2) → 100×", -0.9, 0.6)):
    y = 10 ** min(v, 2); a.plot([v], [y], "o", color=MAR, ms=6); a.text(v + dx, y * f, t, fontsize=8.5, va="center")
a.set_yscale("log"); a.set_xlabel("ν, tail of the discreteness prior"); a.set_ylabel("loss of coherence, 100 TeV ÷ 10 TeV")
a.set_title("(d) The deciding number: decoherence 100 TeV ÷ 10 TeV", loc="left", fontsize=10.5)

fig.tight_layout(); fig.savefig("qg_family.png", dpi=160); print("wrote qg_family.png")
