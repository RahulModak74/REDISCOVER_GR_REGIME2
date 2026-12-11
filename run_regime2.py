"""MW Regime 2 on pre-1915 data: which field equations does the 1915 sky allow?

Stage A  solver data: numerical geodesics over the (gamma, beta) metric family
Stage B  learned surrogate (the manifold the inference runs on) + law read-out + gate
Stage C  known-truth gates: synthetic Newcomb-like data from known theories
Stage D  Bayesian posterior on the real Newcomb 1895 numbers (Pyro NUTS)
Stage E  residuals per planet
Stage F  the family of field equations the posterior allows (scalar-tensor map)
Stage G  experiment validator: predicted deflection, then held-out 1919 and Cassini
"""
import json, math, time
import numpy as np, torch, pyro, pyro.distributions as dist
from pyro.infer import MCMC, NUTS
import solver
from data_pre1915 import *

rng = np.random.default_rng(1915)
torch.manual_seed(1915); pyro.set_rng_seed(1915)
OUT = {}
G_BOX, B_BOX = (-2.0, 3.0), (-3.0, 4.0)
t0 = time.time()

# ---------------- Stage A: solver data over theory space ----------------
def sample_theories(n):
    return rng.uniform(*G_BOX, n), rng.uniform(*B_BOX, n)

N = 600
g, b = sample_theories(N)
a_g = 10 ** rng.uniform(6.5, 9.0, N)              # semi-major axis in GM/c^2 units
e_ = rng.uniform(0.0, 0.3, N)
dphi = np.array([solver.perihelion_shift(a_g[i], e_[i], g[i], b[i]) for i in range(N)])
# Newtonian scale only (no relativistic form assumed): y = dphi * a(1-e^2) / (2 pi)
y = dphi * a_g * (1 - e_ ** 2) / (2 * math.pi)
r0 = 10 ** rng.uniform(5.0, 7.0, N)
defl = np.array([solver.light_deflection(r0[i], g[i], b[i]) for i in range(N)])
z = defl * r0                                     # deflection in units of GM/(c^2 r0)
print(f"[A] {N} orbits + {N} light rays integrated, {time.time()-t0:.0f}s")

# law read-out from solver data: least squares on a neutral feature library
lib_names = ["1", "gamma", "beta", "gamma^2", "beta^2", "gamma*beta", "e^2", "1/a"]
X = np.c_[np.ones(N), g, b, g**2, b**2, g*b, e_**2, 1/a_g]
cy, *_ = np.linalg.lstsq(X, y, rcond=None)
cz, *_ = np.linalg.lstsq(X, z, rcond=None)
OUT["law_perihelion"] = dict(zip(lib_names, np.round(cy, 4).tolist()))
OUT["law_deflection"] = dict(zip(lib_names, np.round(cz, 4).tolist()))
OUT["law_max_resid"] = [float(np.abs(X @ cy - y).max()), float(np.abs(X @ cz - z).max())]
print("[A] perihelion law  dphi*a(1-e^2)/2pi =", OUT["law_perihelion"])
print("[A] deflection law  delta*r0/(GM/c^2) =", OUT["law_deflection"])

# ---------------- Stage B: learned surrogate (manifold) + gate ----------------
def feats(gm, bt, e, la):
    return torch.stack([gm, bt, e, (la - 7.75) / 1.25], -1)

Xt = feats(*[torch.tensor(v, dtype=torch.float32) for v in (g, b, e_, np.log10(a_g))])
Yt = torch.tensor(y, dtype=torch.float32)
ntr = 480
net = torch.nn.Sequential(torch.nn.Linear(4, 64), torch.nn.Tanh(), torch.nn.Linear(64, 64),
                          torch.nn.Tanh(), torch.nn.Linear(64, 1))
opt = torch.optim.Adam(net.parameters(), 3e-3)
for it in range(6000):
    opt.zero_grad(); loss = ((net(Xt[:ntr]).squeeze(-1) - Yt[:ntr]) ** 2).mean(); loss.backward(); opt.step()
    if it == 4000:
        for pg in opt.param_groups: pg["lr"] = 5e-4
with torch.no_grad():
    err = (net(Xt[ntr:]).squeeze(-1) - Yt[ntr:]).abs()
OUT["surrogate_heldout_max_abs_err"] = float(err.max())
OUT["surrogate_heldout_rms"] = float(err.pow(2).mean().sqrt())
gate_B = float(err.max()) < 0.05      # y spans about -5..10; 0.05 ~ 1% of Mercury's GR value 3
print(f"[B] surrogate held-out max|err| {err.max():.4f} rms {OUT['surrogate_heldout_rms']:.4f} gate {'PASS' if gate_B else 'FAIL'}")

planets = list(PRE_1915)
P_a = torch.tensor([PRE_1915[p][0] * AU / GM_SUN_C2 for p in planets])
P_e = torch.tensor([PRE_1915[p][1] for p in planets])
P_T = torch.tensor([PRE_1915[p][2] for p in planets])
P_obs = torch.tensor([PRE_1915[p][3] for p in planets])
P_sig = torch.tensor([PRE_1915[p][4] for p in planets])
SCALE = (P_e * 2 * math.pi / (P_a * (1 - P_e ** 2)) * (CENTURY_DAYS / P_T) * ARCSEC).float()

def predict_edpi(gm, bt):
    """e * dpi/dt in arcsec/cy for each planet, from the learned surrogate."""
    gm = gm.reshape(-1, 1).expand(-1, 4); bt = bt.reshape(-1, 1).expand(-1, 4)
    f = feats(gm, bt, P_e.float().expand_as(gm), torch.log10(P_a).float().expand_as(gm))
    return net(f).squeeze(-1) * SCALE

def model(obs, extra=None):
    gm = pyro.sample("gamma", dist.Uniform(*G_BOX))
    bt = pyro.sample("beta", dist.Uniform(*B_BOX))
    pyro.sample("newcomb", dist.Normal(predict_edpi(gm, bt).squeeze(0), P_sig).to_event(1), obs=obs)
    for k, (kind, val, sig) in (extra or {}).items():
        if kind == "deflection":   # solver read-out law, delta at the solar limb
            pred = (cz[0] + cz[1] * gm + cz[2] * bt) / (R_SUN / GM_SUN_C2) * ARCSEC
        else:
            pred = gm - 1
        pyro.sample(k, dist.Normal(pred, sig), obs=torch.tensor(val))

def run(obs, extra=None, n=3000, seed=0):
    pyro.set_rng_seed(seed)
    m = MCMC(NUTS(model), num_samples=n, warmup_steps=1000, num_chains=1, disable_progbar=True)
    m.run(obs, extra)
    s = m.get_samples()
    return s["gamma"].numpy(), s["beta"].numpy()

def summ(x):
    q = np.percentile(x, [2.5, 50, 97.5]); return [round(float(v), 4) for v in q]

for p_ in net.parameters(): p_.requires_grad_(False)

# ---------------- Stage C: known-truth gates ----------------
def synth(gm, bt, seed):
    r = np.random.default_rng(seed)
    true = torch.tensor([solver.perihelion_shift(float(P_a[i]), float(P_e[i]), gm, bt) for i in range(4)])
    true = true * P_e * (CENTURY_DAYS / P_T) * ARCSEC
    return (true + torch.tensor(r.normal(0, 1, 4)) * P_sig).float()

gates = {}
for name, (gt, bt) in {"GR (1,1)": (1, 1), "Nordstrom (-1,0.5)": (-1, 0.5), "ridge (0.4,-0.2)": (0.4, -0.2)}.items():
    sg, sb = run(synth(gt, bt, 7), n=1500, seed=1)
    comb = 2 * sg - sb
    lo, hi = np.percentile(comb, [2.5, 97.5])
    ok = lo <= 2 * gt - bt <= hi
    gr_in = lo <= 1 <= hi
    gates[name] = dict(true_2g_minus_b=2 * gt - bt, ci95=[round(lo, 3), round(hi, 3)], truth_recovered=bool(ok),
                       GR_inside=bool(gr_in))
    print(f"[C] {name}: 2g-b 95% [{lo:.3f},{hi:.3f}] truth {2*gt-bt} {'PASS' if ok else 'FAIL'}; GR inside: {gr_in}")
gate_C = all(v["truth_recovered"] for v in gates.values()) and not gates["Nordstrom (-1,0.5)"]["GR_inside"]
OUT["gates_known_truth"] = gates

# ---------------- Stage D: posterior on the real 1895 numbers ----------------
gs, bs = run(P_obs.float(), n=4000, seed=2)
comb = 2 * gs - bs
OUT["pre1915"] = dict(gamma=summ(gs), beta=summ(bs), two_gamma_minus_beta=summ(comb),
                      corr_gamma_beta=round(float(np.corrcoef(gs, bs)[0, 1]), 3),
                      perihelion_factor=summ((2 + comb) / 3))
nord = float((2 + (-2 - 0.5)) / 3)
OUT["pre1915"]["Nordstrom_factor"] = round(nord, 4)
OUT["pre1915"]["GR_on_ridge"] = bool(np.percentile(comb, 2.5) <= 1 <= np.percentile(comb, 97.5))
print("[D] pre-1915 posterior:", OUT["pre1915"])

# ---------------- Stage E: residuals per planet ----------------
with torch.no_grad():
    pred = predict_edpi(torch.tensor(float(np.median(gs))), torch.tensor(float(np.median(bs)))).squeeze(0)
res = ((P_obs - pred) / P_sig).numpy()
OUT["residuals_sigma"] = {p: round(float(r), 2) for p, r in zip(planets, res)}
print("[E] residuals (obs - fit)/sigma:", OUT["residuals_sigma"])

# ---------------- Stage F: family of field equations ----------------
# Scalar-tensor family (Damour & Esposito-Farese 1993):
#   G_mn = 2 d_m phi d_n phi - g_mn (d phi)^2 + 8 pi G T*_mn,  matter couples to A(phi)^2 g,
#   A = exp(a0 phi + b0 phi^2 / 2).  gamma-1 = -2a0^2/(1+a0^2),  beta-1 = b0 a0^2 / (2(1+a0^2)^2)
# a0 = 0 is Einstein 1915 (any b0). Map every posterior sample that the family can represent.
rep = gs < 1
a02 = (1 - gs[rep]) / (1 + gs[rep])
b0 = 2 * (bs[rep] - 1) * (1 + a02) ** 2 / a02
OUT["field_eq_family"] = dict(fraction_representable=round(float(rep.mean()), 3),
                              alpha0_sq=summ(a02), beta0=summ(b0),
                              ridge_relation="beta0 = -8(1+alpha0^2) on the exact ridge 2gamma-beta=1",
                              beta0_over_ridge=summ(b0 / (-8 * (1 + a02))))
print("[F] scalar-tensor family:", OUT["field_eq_family"])

# ---------------- Stage G: experiment validator ----------------
def defl_limb(gm, bt):
    return (cz[0] + cz[1] * gm + cz[2] * bt) / (R_SUN / GM_SUN_C2) * ARCSEC
pred_d = defl_limb(gs, bs)
OUT["predicted_deflection_pre1915"] = summ(pred_d)
# confirm the read-out against the solver itself on 200 posterior samples
idx = rng.choice(len(gs), 200, replace=False)
direct = np.array([solver.light_deflection(R_SUN / GM_SUN_C2, float(gs[i]), float(bs[i])) * ARCSEC for i in idx])
OUT["deflection_readout_vs_solver_max_abs"] = float(np.abs(direct - pred_d[idx]).max())
print("[G] predicted 1919 deflection (pre-1915 posterior), arcsec:", OUT["predicted_deflection_pre1915"])

chain = {}
stages = [["1919 Sobral (4-inch)", "1919 Principe"], ["2003 Cassini"]]
ex = {}
for i, st in enumerate(stages, 1):
    for k in st: ex[k] = HOLDOUT[k]
    gk, bk = run(P_obs.float(), dict(ex), n=4000, seed=2 + i)
    chain["+ " + " + ".join(ex)] = dict(gamma=summ(gk), beta=summ(bk), two_gamma_minus_beta=summ(2 * gk - bk),
                                         deflection=summ(defl_limb(gk, bk)))
    print(f"[G] after {list(ex)}: gamma {summ(gk)} beta {summ(bk)}")
    np.save(f"samples_{i}.npy", np.c_[gk, bk])
OUT["holdout_updates"] = chain
np.save("samples_0.npy", np.c_[gs, bs])
OUT["gates"] = dict(solver_known_truth="see README", surrogate=gate_B, known_truth_recovery=gate_C)
OUT["runtime_s"] = round(time.time() - t0, 1)
json.dump(OUT, open("results.json", "w"), indent=2)
print(f"done {OUT['runtime_s']}s")
