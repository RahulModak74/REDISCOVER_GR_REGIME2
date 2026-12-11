import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = json.load(open("results.json"))
s0, s1, s2 = (np.load(f"samples_{i}.npy") for i in range(3))
fig, ax = plt.subplots(1, 3, figsize=(16, 5))

a = ax[0]
a.scatter(s0[:, 0], s0[:, 1], s=2, alpha=.25, c="#888", label="pre-1915 (Newcomb 1895 only)")
a.scatter(s1[:, 0], s1[:, 1], s=2, alpha=.35, c="#2a7fb8", label="+ 1919 eclipse (held out)")
a.scatter(s2[:, 0], s2[:, 1], s=4, alpha=.6, c="#d62728", label="+ 2003 Cassini (held out)")
a.plot(1, 1, "k*", ms=14, label="Einstein 1915 (GR)")
a.plot(-1, 0.5, "kx", ms=10, mew=2, label="Nordström 1913")
gg = np.linspace(-2, 3, 10); a.plot(gg, 2 * gg - 1, "k--", lw=.8, label="exact ridge 2γ − β = 1")
a.set_xlim(-2, 3); a.set_ylim(-3, 4); a.set_xlabel("γ  (space curvature per unit mass)"); a.set_ylabel("β  (non-linearity of g₀₀)")
a.set_title("Theories the sky allows: a family, then one"); a.legend(fontsize=7, loc="upper left")

a = ax[1]
d0 = (R["law_deflection"]["1"] + R["law_deflection"]["gamma"] * s0[:, 0] + R["law_deflection"]["beta"] * s0[:, 1]) / (6.957e8 / 1476.625) * 206264.806
a.hist(d0, bins=60, color="#888", alpha=.7, density=True, label="MW prediction from pre-1915 posterior")
for v, e, lab, c in [(1.98, .12, "Sobral 1919", "#2a7fb8"), (1.61, .30, "Príncipe 1919", "#6baed6")]:
    a.axvspan(v - e, v + e, color=c, alpha=.3, label=lab)
a.axvline(1.751, color="k", lw=1.2, label="GR 1.75″"); a.axvline(0.875, color="k", ls=":", label="Einstein 1911 / Newton 0.87″")
a.set_xlabel("light deflection at solar limb (″)"); a.set_title("Which experiment breaks the family: light bending")
a.legend(fontsize=7)

a = ax[2]
r = R["residuals_sigma"]
cols = ["#d62728" if abs(v) > 1.5 else "#2a7fb8" for v in r.values()]
a.bar(list(r), list(r.values()), color=cols); a.axhline(0, color="k", lw=.8)
for y in (-2, 2): a.axhline(y, color="k", ls=":", lw=.8)
a.set_ylabel("(Newcomb − posterior fit) / σ"); a.set_title("Residuals: what no metric in the family explains")
plt.tight_layout(); plt.savefig("regime2_pre1915.png", dpi=130)
print("saved regime2_pre1915.png")
