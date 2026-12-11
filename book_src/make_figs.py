"""Figures for 'MW: From Data to Laws' (Regime 2). Reads the run in REDISCOVER_GR_REGIME2."""
import sys, json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import os
RUN = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RUN)
import solver
R = json.load(open(f"{RUN}/results.json"))
S = [np.load(f"{RUN}/samples_{i}.npy") for i in range(3)]
MAR, MARL, AMB, GRY, INK = "#8b1a2b", "#e8a5a5", "#e3a33f", "#9a9a9a", "#222"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
LIMB = 6.957e8 / 1476.625 ; AS = 206264.806
def defl(s): return (1 + s[:, 0]) / 2 * 4 / LIMB * AS

# 1 · two regimes
fig, ax = plt.subplots(figsize=(11, 3.6)); ax.axis("off"); ax.set_xlim(0, 11.3); ax.set_ylim(0, 3.6)
def row(y, title, boxes, col, light):
    ax.text(0.05, y + 0.62, title, fontsize=11, fontweight="bold", color=col)
    x = 0.05
    for i, t in enumerate(boxes):
        w = 2.05
        ax.add_patch(FancyBboxPatch((x, y - 0.32), w, 0.72, boxstyle="round,pad=0.03", fc=light, ec=col, lw=1.2))
        ax.text(x + w / 2, y + 0.04, t, ha="center", va="center", fontsize=8.6)
        if i < len(boxes) - 1: ax.annotate("", (x + w + 0.17, y + 0.04), (x + w + 0.02, y + 0.04), arrowprops=dict(arrowstyle="->", color=col, lw=1.4))
        x += w + 0.2
row(2.55, "Regime 1 · the law is known (Edition 3: the solver)",
    ["Known PDE\n(DFN, Maxwell, ...)", "Laws as priors", "Manifold learned once\nfrom solver data", "Answers on a CPU\nwith a range", "Production"], MAR, "#f8e3e3")
row(0.85, "Regime 2 · the law is NOT known (this book: the experiment validator)",
    ["Data + laws known\nnext door, as priors", "Open coefficients\n= a space of theories", "Posterior =\na FAMILY of laws", "Residuals + the\nexperiment that decides", "New data:\nfamily -> ONE"], AMB, "#fdf1dc")
plt.savefig("fig/regimes.png", dpi=170, bbox_inches="tight"); plt.close()

# 2 · family to one (three snapshots)
fig, ax = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
titles = ["1915: a whole family of universes", "1919: the eclipse strikes", "2003: Cassini. One survivor."]
cols = [GRY, AMB, MAR]
for k in range(3):
    a = ax[k]
    for j in range(k): a.scatter(S[j][::3, 0], S[j][::3, 1], s=1.5, c="#ddd")
    a.scatter(S[k][:, 0], S[k][:, 1], s=2, alpha=.35, c=cols[k])
    gg = np.linspace(-2, 3, 5); a.plot(gg, 2 * gg - 1, ls="--", c=INK, lw=.7)
    a.plot(1, 1, "*", c="k", ms=13); a.plot(-1, .5, "x", c="k", ms=9, mew=2)
    a.text(1.12, .72, "Einstein", fontsize=9, fontweight="bold"); a.text(-0.92, .25, "Nordström (ruled out)", fontsize=8)
    a.set_xlim(-2, 3); a.set_ylim(-3, 4); a.set_title(titles[k], fontsize=10.5, color=cols[k] if k else INK); a.set_xlabel("dial γ: how much the Sun bends space")
ax[0].set_ylabel("dial β: how much gravity feeds on itself")
plt.tight_layout(); plt.savefig("fig/family_to_one.png", dpi=170); plt.close()

# 3 · law read-out from the solver
rng = np.random.default_rng(3)
n = 150
g, b = rng.uniform(-2, 3, n), rng.uniform(-3, 4, n)
a_, e_ = 10 ** rng.uniform(6.5, 9, n), rng.uniform(0, .3, n)
y = np.array([solver.perihelion_shift(a_[i], e_[i], g[i], b[i]) for i in range(n)]) * a_ * (1 - e_**2) / (2 * np.pi)
r0 = 10 ** rng.uniform(5, 7, n)
z = np.array([solver.light_deflection(r0[i], g[i], b[i]) for i in range(n)]) * r0
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].scatter(2 + 2 * g - b, y, s=10, c=MAR); ax[0].plot([-6, 11], [-6, 11], c=INK, lw=.7)
ax[0].set_xlabel("2 + 2γ − β   (read-out law)"); ax[0].set_ylabel("perihelion shift from geodesics\n× a(1−e²) / 2π   (GM/c² = 1)")
ax[0].set_title("Planets: the formula MW* pulled out", fontsize=10.5)
ax[1].scatter(2 + 2 * g, z, s=10, c=AMB); ax[1].plot([-2, 8], [-2, 8], c=INK, lw=.7)
ax[1].set_xlabel("2 + 2γ   (read-out law; β drops out)"); ax[1].set_ylabel("light deflection from null geodesics\n× r₀   (GM/c² = 1)")
ax[1].set_title("Light: the formula MW* pulled out", fontsize=10.5)
plt.tight_layout(); plt.savefig("fig/readout.png", dpi=170); plt.close()
print("readout max err", np.abs(y - (2 + 2 * g - b)).max(), np.abs(z - (2 + 2 * g)).max())

# 4 · field-equation family
s = S[0]; rep = s[:, 0] < 1
a02 = (1 - s[rep, 0]) / (1 + s[rep, 0]); b0 = 2 * (s[rep, 1] - 1) * (1 + a02) ** 2 / a02
fig, ax = plt.subplots(figsize=(8.5, 2.7))
ax.scatter(a02, b0, s=2, alpha=.3, c=GRY, label="universes MW* found in the 1915 data")
xx = np.logspace(-3, 2, 200); ax.plot(xx, -8 * (1 + xx), c=MAR, lw=2, label="the family: β₀ = −8(1 + α₀²)")
ax.set_xscale("log"); ax.set_ylim(-150, 40); ax.set_xlim(1e-3, 60)
ax.axvline(1e-3, c="k", lw=3); ax.text(1.15e-3, 25, "this end:\nEinstein", fontsize=9, fontweight="bold")
ax.set_xlabel("α₀²: how strongly the extra field grips matter"); ax.set_ylabel("β₀: how that grip changes")
ax.set_title("A family of Einstein-like equations, all fitting the 1915 sky", fontsize=10.5); ax.legend(fontsize=8, loc="lower left")
plt.tight_layout(); plt.savefig("fig/field_family.png", dpi=170); plt.close()

# 5 · deciding experiment
fig, ax = plt.subplots(figsize=(8.5, 4.2))
h1, _, _ = ax.hist(defl(S[1]), bins=50, density=True, color=AMB, alpha=.75, label="after the 1919 eclipse")
ax.hist(defl(S[0]), bins=50, density=True, color="#bbb", alpha=.8, label="MW* in 1915: \"somewhere from 0 to 2.9 arcseconds\"")
top = h1.max()
for v, e_, lab, yy in [(1.98, .12, "Sobral 1919  1.98 ± 0.12″", 1.32), (1.61, .30, "Príncipe 1919  1.61 ± 0.30″", 1.18)]:
    ax.errorbar(v, yy * top, xerr=e_, fmt="o", c=MAR, capsize=4); ax.text(v + e_ + .04, yy * top - .03 * top, lab, fontsize=8, color=MAR)
for x, ls, lab in [(1.751, "-", "GR 1.75″"), (.875, ":", "Einstein 1911 / Newton 0.87″"), (0, "--", "Nordström 0″")]:
    ax.axvline(x, c="k", ls=ls, lw=1); ax.text(x + .02, 1.47 * top, lab, fontsize=8)
ax.set_ylim(0, 1.55 * top); ax.set_yticks([]); ax.set_xlabel("light deflection at the Sun's edge (arcseconds)")
ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(0.1, .88), frameon=False); ax.spines["left"].set_visible(False)
plt.tight_layout(); plt.savefig("fig/deciding.png", dpi=170); plt.close()

# 6 · residuals
r = R["residuals_sigma"]
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.bar(list(r), list(r.values()), color=[MAR if abs(v) > 1.5 else GRY for v in r.values()])
ax.axhline(0, c="k", lw=.7); [ax.axhline(v, c="k", ls=":", lw=.7) for v in (-2, 2)]
for i, v in enumerate(r.values()): ax.text(i, v + (.08 if v >= 0 else -.25), f"{v:+.2f}σ", ha="center", fontsize=9)
ax.set_ylabel("how far off (in error bars)"); ax.set_ylim(-1, 2.3)
plt.tight_layout(); plt.savefig("fig/residuals.png", dpi=170); plt.close()
print("figs done")

# ---------------- blind battery ----------------
BB = os.path.join(RUN, "BLIND_BATTERY")
BR = json.load(open(os.path.join(BB, "results.json")))
from importlib import util as _u
_sp = _u.spec_from_file_location("bs", os.path.join(BB, "battery_solver.py")); 
BOXB = {"sei": (-20.6, -18.6), "pl": (-12.0, -10.0)}
w0 = np.load(os.path.join(BB, "data/post_family.npy")); w1 = np.load(os.path.join(BB, "data/post_after.npy"))
Gb = w0.shape[0]; xs = np.linspace(*BOXB["sei"], Gb); ys = np.linspace(*BOXB["pl"], Gb)
tr = BR["reveal"]["truth"]
def hdr_level(w, m=0.95):
    v = np.sort(w.ravel())[::-1]; return v[np.searchsorted(np.cumsum(v), m)]
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
for a, w, t, c in [(ax[0], w0, "First weeks of data: a family of ageing mixes", GRY), (ax[1], w1, "After one cold test: the family collapses", MAR)]:
    a.contourf(xs, ys, w.T, levels=[hdr_level(w), w.max() * 1.01], colors=[c], alpha=.55)
    a.contour(xs, ys, w.T, levels=[hdr_level(w)], colors=[c], linewidths=1.2)
    a.plot(tr["sei"], tr["pl"], "*", c="k", ms=15); a.text(tr["sei"] + .06, tr["pl"] + .05, "the sealed answer\n(revealed at the end)", fontsize=8)
    a.set_xlim(*BOXB["sei"]); a.set_ylim(*BOXB["pl"]); a.set_title(t, fontsize=10.5, color=c if c == MAR else INK)
    a.set_xlabel("dial 1: normal ageing (SEI growth), weak → strong")
    a.text(-18.75, -11.9, "mostly\nnormal ageing", ha="right", fontsize=8, color="#555"); a.text(-20.5, -10.15, "mostly plating", fontsize=8, color="#555")
ax[0].set_ylabel("dial 2: lithium plating, weak → strong")
for a in ax: a.set_xticks([]); a.set_yticks([])
plt.tight_layout(); plt.savefig("fig/battery_family.png", dpi=170); plt.close()

ct = BR["candidate_tests"]
names = {"cold": "Cold test\n5 °C, 1C, 50 cycles", "longer": "Wait and see\n100 more cycles", "hot": "Hot test\n45 °C, C/2, 50 cycles"}
order = sorted(ct, key=lambda c: -ct[c]["spread_over_noise"])
fig, ax = plt.subplots(figsize=(7.5, 3.1))
vals = [ct[c]["spread_over_noise"] for c in order]
ax.barh([names[c] for c in order][::-1], vals[::-1], color=[MAR if c == BR["chosen_test"] else GRY for c in order][::-1])
for i, v in enumerate(vals[::-1]): ax.text(v + .2, i, f"{v:.1f}×", va="center", fontsize=10, fontweight="bold")
ax.set_xlabel("how strongly the test splits the family (× measurement noise)"); ax.set_xlim(0, max(vals) * 1.2)
plt.tight_layout(); plt.savefig("fig/battery_tests.png", dpi=170); plt.close()

fig, ax = plt.subplots(figsize=(7.5, 2.4))
f, a_ = BR["family"]["plating_share_pct"], BR["after_test"]["plating_share_pct"]
for y, q, c, lab in [(1, f, GRY, "first weeks"), (0, a_, MAR, "after the cold test")]:
    ax.plot([q[0], q[2]], [y, y], lw=10, c=c, solid_capstyle="round"); ax.text(q[2] + 1.5, y, f"{lab}: {q[0]:.0f}–{q[2]:.0f}%", va="center", fontsize=9)
ax.axvline(tr["plating_share_pct"], c="k", lw=1.5); ax.text(tr["plating_share_pct"], 1.62, f"sealed answer: {tr['plating_share_pct']:.0f}%", ha="center", fontsize=9, fontweight="bold", bbox=dict(fc="white", ec="none", pad=1))
ax.set_xlim(0, 110); ax.set_ylim(-.6, 1.9); ax.set_yticks([]); ax.set_xlabel("share of lost lithium that went to plating (%)"); ax.spines["left"].set_visible(False)
plt.tight_layout(); plt.savefig("fig/battery_share.png", dpi=170); plt.close()
print("battery figs done")
