"""MW* manifold (Solver Edition 3, ch. 11-12) -> a parameterized family of low-energy quantum-gravity phenomenologies.

This is a mathematical map, not a physical theory. The manifold's priors are read through a stated dictionary:
  C3  dx*dt >= l_P^2 (the Doplicher-Fredenhagen-Roberts spacetime uncertainty relation)  -> non-commutative spacetime.
      Three branches realise it: canonical theta (Moyal), kappa-type (universal linear dispersion),
      EFT-type (helicity-dependent, birefringent linear dispersion). All carry a quadratic dispersion term.
  C6  Student-t(nu) discreteness events -> random phase kicks per Planck cell along a path -> decoherence
      Gamma(E) = zeta * M_Pl * (E/M_Pl)^n_D,  n_D = nu for nu < 2 (stable-law tail), n_D = 2 for nu >= 2.
  App. A  dx*dt >= l_P^2 (1 + beta R l_P^2): beta enters as R*l_P^2, reported, not mapped (see results).
Coefficients (xi1, xi2, lambda_theta, zeta) are 1 for a 'natural' Planck-scale member.

  python3 qg_family.py            # gates, family map, experiment ranking -> results.json, family.png
"""
import json, math, numpy as np
from scipy.special import kv, gamma as G, logsumexp
from scipy.stats import norm, t as student_t
from bounds import BOUNDS, E_PL_GEV, Z95, Z90

rng = np.random.default_rng(0)
OUT = {"claim": "a mathematical family consistent with published bounds, and the observation that best splits it; "
                "not a physical theory"}
B = BOUNDS
BRANCHES = ["Moyal (canonical theta)", "kappa-type (universal linear)", "EFT-type (birefringent linear)"]
NU = B["nu_decoherence"]; NS = sorted(NU["gamma90_eV"])

def log10_gamma90_GeV(n):              # IceCube limits at integer n, log-linear in n between them
    return np.interp(n, NS, [math.log10(NU["gamma90_eV"][k] * 1e-9) for k in NS])

def log10_gamma_natural_GeV(n, E=NU["E0_GeV"]):   # zeta = 1
    return math.log10(E_PL_GEV) + n * np.log10(E / E_PL_GEV)

def C_stable(nu):                       # 1 - phi(t) ~ C |t|^nu for a unit Student-t(nu), nu < 2
    A = G((nu + 1) / 2) / (math.sqrt(nu * math.pi) * G(nu / 2)) * nu ** ((nu + 1) / 2)
    c = 2 * A / nu
    return c * math.pi / 2 if abs(nu - 1) < 1e-9 else c * G(1 - nu) * math.cos(math.pi * nu / 2)

def phi_student(tt, nu):                # exact characteristic function of a unit Student-t(nu)
    x = math.sqrt(nu) * abs(tt)
    return kv(nu / 2, x) * x ** (nu / 2) / (G(nu / 2) * 2 ** (nu / 2 - 1))

# ======================================================================= known-truth gates
gates = {}
# G1: the C6 -> decoherence dictionary. N Planck cells, kick a = E*l_P per cell: coherence = phi(a)^N = exp(-N C a^nu)?
g1 = {}
for nu in (0.5, 0.8, 1.0, 1.5):
    a = 1e-6; N = 1.0 / (C_stable(nu) * a ** nu)          # chosen so that the predicted damping is exp(-1)
    exact = N * -math.log(phi_student(a, nu))
    g1[f"nu={nu}"] = {"predicted_-log_coherence": 1.0, "exact": round(exact, 5)}
nu, a, N, M = 0.8, 1e-3, None, 4000                       # Monte Carlo with real Student-t draws
N = int(round(1.0 / (C_stable(nu) * a ** nu)))
S = np.zeros(M)
for _ in range(N): S += a * student_t.rvs(nu, size=M, random_state=rng)
mc = -math.log(abs(np.mean(np.exp(1j * S))))
g1["monte_carlo_nu=0.8"] = {"cells": N, "paths": M, "predicted": round(N * C_stable(nu) * a ** nu, 4), "measured": round(mc, 4)}
gates["G1_stable_law_decoherence"] = {**g1, "pass": bool(all(abs(v["exact"] - 1) < 0.01 for k, v in g1.items() if "exact" in v)
                                      and abs(mc - g1["monte_carlo_nu=0.8"]["predicted"]) < 0.1)}
# G2: expected-information-gain estimator on a case with an exact answer: theta~N(0,1), y=theta+N(0,s^2)
def eig(u_samples, k, n_outer=3000, n_inner=6000, labels=None):
    """EIG (bits) of y = k*u + N(0, I). u: (N,) or (N, channels), in units of today's 1-sigma width; k = sensitivity
    gain. labels: if given, information about the discrete label only. Nested Monte Carlo, all in log space."""
    U = u_samples if u_samples.ndim == 2 else u_samples[:, None]
    i_out = rng.choice(len(U), n_outer, replace=False)
    i_in = rng.choice(len(U), min(n_inner, len(U)), replace=False)
    y = k * U[i_out] + rng.standard_normal((n_outer, U.shape[1]))
    ll = -0.5 * ((y[:, None, :] - k * U[i_in][None, :, :]) ** 2).sum(-1)      # (outer, inner)
    ll_self = -0.5 * ((y - k * U[i_out]) ** 2).sum(-1)                         # each outer member's own term
    # prior-contrastive estimate (Foster et al. 2020): the outer member joins its own contrast set, so the
    # estimate stays finite (at most log2(n_inner+1) bits) and is a lower bound on the true EIG
    full = np.c_[ll, ll_self]
    log_marg = logsumexp(full, 1) - math.log(full.shape[1])
    if labels is None:
        log_cond = ll_self
    else:
        L_in, L_out = labels[i_in], labels[i_out]
        same = np.c_[L_in[None, :] == L_out[:, None], np.ones(n_outer, bool)]
        log_cond = logsumexp(np.where(same, full, -np.inf), 1) - np.log(same.sum(1))
    return float(np.mean(log_cond - log_marg) / math.log(2))
uu = rng.standard_normal(40000)
g2 = {f"k={k}": {"exact": round(0.5 * math.log2(1 + k * k), 3), "estimated": round(eig(uu, k), 3)} for k in (1, 3, 10)}
gates["G2_information_gain_estimator"] = {**g2, "pass": bool(all(abs(v["exact"] - v["estimated"]) < 0.08 for v in g2.values()))}
# G3: a member sitting exactly on a published limit gets likelihood exp(-z^2/2)
def u_tof_lin(xi1): return xi1 / (B["grb_tof_linear"]["xi_max"] / Z95)
gates["G3_bound_encoding"] = {"member_on_LHAASO_limit_u": round(float(u_tof_lin(0.1)), 4), "expected": Z95,
                              "pass": bool(abs(u_tof_lin(0.1) - Z95) < 1e-9)}
OUT["gates"] = gates
for k, v in gates.items(): print("[gate]", k, "PASS" if v["pass"] else "FAIL", json.dumps(v))
assert all(v["pass"] for v in gates.values()), "a known-truth gate failed; stopping"

# ======================================================================= the family map (prior-free)
xi1_max, xi2_max = B["grb_tof_linear"]["xi_max"], B["grb_tof_quadratic"]["xi_max"]
pol_max = B["grb_polarization"]["xi_max"]
lam_max = (E_PL_GEV / B["clock_noncommutative"]["Lambda_min_GeV"]) ** 2
zeta_rows = []
for nuv in (0.5, 0.8, 1.0, 1.5, 2.0, 3.0):
    nD = min(nuv, 2.0)
    lzmax = float(log10_gamma90_GeV(nD) - log10_gamma_natural_GeV(nD))
    row = {"nu": nuv, "n_D": nD, "log10_zeta_max": round(lzmax, 2)}
    if nuv < 2:                                       # zeta = C_nu * sigma_kick^nu  ->  largest kick scale per Planck cell
        row["log10_kick_scale_max"] = round((lzmax - math.log10(C_stable(nuv))) / nuv, 2)
    zeta_rows.append(row)
FAMILY = {
    "linear_dispersion": {
        "Moyal": "absent (xi1 = 0): unconstrained by time of flight",
        "kappa_type_xi1_max": xi1_max, "kappa_decades_below_natural": round(-math.log10(xi1_max), 2),
        "EFT_type_xi1_max": pol_max, "EFT_decades_below_natural": round(-math.log10(pol_max), 2)},
    "quadratic_dispersion": {"xi2_max": float(f"{xi2_max:.3g}"), "decades_of_room_above_natural": round(math.log10(xi2_max), 2)},
    "non_commutativity_canonical": {"lambda_theta_max": float(f"{lam_max:.3g}"),
                                    "decades_of_room_above_natural": round(math.log10(lam_max), 2),
                                    "Lambda_NC_natural_GeV": E_PL_GEV, "Lambda_NC_min_GeV": 1e4},
    "decoherence_zeta_max_by_nu": zeta_rows,
    "curvature_term_beta": {"R_lP2_at_Earth_surface": None},
}
# App. A beta: R ~ 8 pi G rho / c^2 inside matter; l_P^2 = 2.61e-70 m^2.  rho in kg/m^3.
GN, c, lP2 = 6.674e-11, 2.998e8, 2.612e-70
FAMILY["curvature_term_beta"] = {k: float(f"{8 * math.pi * GN * rho / c ** 2 * lP2:.2g}") for k, rho in
                                 {"R_lP2_Earth_rock": 5.5e3, "R_lP2_neutron_star_core": 5e17}.items()}
FAMILY["curvature_term_beta"]["reading"] = "beta multiplies R*l_P^2 <= 1e-80: no foreseeable observation sees it"
OUT["family_map"] = FAMILY
print("[family]", json.dumps(FAMILY, indent=1))

# ======================================================================= posterior over members, then rank experiments
NS_ = 3_000_000
br = rng.integers(0, 3, NS_)
LO, HI = -60.0, 5.0                                   # broad uniform proposal for every log10 coefficient
lx1, lx2, llam, lz = (rng.uniform(LO, HI, NS_) for _ in range(4))
nu_s = rng.uniform(0.3, 4.0, NS_); nD = np.minimum(nu_s, 2.0)
xi1 = np.where(br == 0, 0.0, 10 ** lx1)
u = {  # each observable in units of today's 1-sigma width (bound / z)
    "grb_tof_linear":    np.where(br > 0, xi1 / (xi1_max / Z95), 0.0),
    "grb_tof_quadratic": 10 ** lx2 / (xi2_max / Z95),
    "grb_polarization":  np.where(br == 2, xi1 / (pol_max / Z95), 0.0),
    "nu_decoherence":    10 ** (lz + np.log10(E_PL_GEV) + nD * np.log10(NU["E0_GeV"] / E_PL_GEV) - log10_gamma90_GeV(nD)) * Z90,
    "clock_noncommutative": np.where(br == 0, 10 ** llam / (lam_max / Z95), 0.0),
}
loglik = -0.5 * sum(np.minimum(v, 1e150) ** 2 for v in u.values())
# a future two-energy design (not a bound): coherence measured at 10 TeV and at 100 TeV, each with today's
# energy-independent damping sensitivity (IceCube n=0 limit, 2.36e-15 eV at 90% CL). The ratio reads n_D = nu.
E_LO, E_HI = 1e4, 1e5
sig0 = NU["gamma90_eV"][0] * 1e-9 / Z90
lg = lambda E: lz + np.log10(E_PL_GEV) + nD * np.log10(E / E_PL_GEV)
u["nu_decoherence_two_energy"] = np.c_[10 ** lg(E_LO) / sig0, 10 ** lg(E_HI) / sig0]
active = [lx1, lx2, llam, lz]                         # (lx1 is ignored for Moyal, llam for kappa/EFT: harmless)

def prior_logw(kind):
    if kind == "flat":                                 # log-uniform over the whole proposal box
        return np.zeros(NS_)
    s = float(kind.split("=")[1])                      # naturalness: log10 coefficient ~ N(0, s)
    return sum(norm.logpdf(x, 0, s) for x in active)

EXPERIMENTS = {
    "grb_tof_linear": "TeV photon arrival times from GRBs / AGN flares, linear term (CTAO, LHAASO)",
    "grb_tof_quadratic": "same photons, quadratic term",
    "grb_polarization": "GRB polarimetry (birefringence)",
    "nu_decoherence": "neutrino oscillation coherence at TeV-PeV (IceCube-Gen2, KM3NeT)",
    "clock_noncommutative": "next-generation optical / nuclear clock comparisons",
    "nu_decoherence_two_energy": "neutrino coherence at 10 TeV AND 100 TeV (energy slope = nu); assumed design, see notes",
}
POST = {}
for kind in ("nat=5", "nat=10", "nat=20", "flat"):
    lw = prior_logw(kind) + loglik
    w = np.exp(lw - lw.max()); w /= w.sum()
    ess = 1 / np.sum(w ** 2)
    pr = np.exp(prior_logw(kind) - prior_logw(kind).max()); pr /= pr.sum()
    idx = rng.choice(NS_, 30000, p=w)
    rec = {"effective_samples": int(ess),
           "branch_posterior": {BRANCHES[b]: round(float(w[br == b].sum()), 3) for b in range(3)},
           "P(nu<2) heavy-tail discreteness": {"prior": round(float(pr[nu_s < 2].sum()), 3), "posterior": round(float(w[nu_s < 2].sum()), 3)},
           "P(nu<1)": {"prior": round(float(pr[nu_s < 1].sum()), 3), "posterior": round(float(w[nu_s < 1].sum()), 3)}}
    lab_b, lab_nu = br[idx], (nu_s[idx] < 2).astype(int)
    rank = {}
    for kk in (3, 10, 100):
        rank[f"k={kk}"] = {e: {"bits_all_PCE_lower_bound": round(eig(u[e][idx], kk), 3),
                               "bits_branch": round(eig(u[e][idx], kk, labels=lab_b), 3),
                               "bits_nu_class": round(eig(u[e][idx], kk, labels=lab_nu), 3)} for e in EXPERIMENTS}
    rec["experiment_ranking"] = rank
    rec["winner_by_k"] = {kk: max(r, key=lambda e: r[e]["bits_all_PCE_lower_bound"]) for kk, r in rank.items()}
    POST[kind] = rec
    print(f"[posterior {kind}] ess={int(ess)}", json.dumps({k: v for k, v in rec.items() if k != "experiment_ranking"}))
    for kk, r in rank.items(): print("   ", kk, json.dumps(r))
OUT["posterior"] = POST
OUT["experiments"] = EXPERIMENTS
OUT["notes"] = ["k = assumed common sensitivity gain over today's bound for every experiment (no instrument forecast is cited)",
                "posterior rankings depend on the prior; the family map above does not",
                "kappa-type and EFT branches are treated as clock-silent; the Moyal branch has no linear term",
                "TOF linear and quadratic come from the same photons; they are ranked separately to show which term carries the information",
                "nu_decoherence_two_energy is an assumed design (10 TeV + 100 TeV at today's n=0 damping sensitivity), used only to show which observable reads nu"]
json.dump(OUT, open("results.json", "w"), indent=1)
lw = prior_logw("nat=10") + loglik; w = np.exp(lw - lw.max()); w /= w.sum()
idx = rng.choice(NS_, 30000, p=w)                     # one set of rows for every column
np.savez_compressed("posterior_nat10.npz", branch=br[idx], log10_xi1=lx1[idx], log10_xi2=lx2[idx],
                    log10_lambda_theta=llam[idx], log10_zeta=lz[idx], nu=nu_s[idx])
print("wrote results.json")
