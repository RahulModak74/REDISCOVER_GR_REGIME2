# MW_REDISCOVER_GR — Einstein's equations from the 1915 sky, as a family first and then one

**Book:** [`MW_BOOK_REGIME2/MW_From_Data_to_Laws_Regime2.pdf`](MW_BOOK_REGIME2/MW_From_Data_to_Laws_Regime2.pdf),
*MW: From Data to Laws* (26 pp), Regime 2 of the Modak–Walawalkar (MW) framework, companion to Edition 3
*MW: A New Mathematical Solver*. Book source and figures: `MW_BOOK_REGIME2/src`.

Part of the MW family of open repositories:
[MW_Geometric_Intelligence](https://github.com/RahulModak74/MW_Geometric_Intelligence) (theory, wind turbine) ·
[QUANTUM_GRAVITY_WITH_MW](https://github.com/RahulModak74/QUANTUM_GRAVITY_WITH_MW) (GR + QM, Kerr) ·
[Quantum_Compute_MW](https://github.com/RahulModak74/Quantum_Compute_MW) ·
[MW_Robotics](https://github.com/RahulModak74/MW_Robotics).

**Regime 1** (book *MW: A New Mathematical Solver*, Ed. 3): the PDE is known; MW learns its manifold and answers fast.
**Regime 2** (this repo): the law is *not* known. MW acts as an **experiment validator**: the posterior is the
family of theories the data allows, the residuals show what no member explains, and the posterior predicts which
experiment breaks the family. Held-out later experiments then test those predictions.

Input data: the four numbers Einstein had in November 1915 (Newcomb 1895 anomalous perihelion motions, `e·dπ`
in ″/century: Mercury 8.48±0.43, Venus −0.05±0.25, Earth 0.10±0.13, Mars 0.75±0.35). Nothing else is fitted.

## Priors = pre-1915 laws, not GR
| Law (pre-1915) | Becomes |
|---|---|
| Eötvös 1889/1906-09: universality of free fall | gravity is a metric (test bodies follow geodesics) |
| Michelson–Morley 1887, Einstein 1905 | Minkowski far from the Sun |
| Newton / Kepler | g₀₀ = −(1 − 2U + …) at first order, U = GM/c²r |

Left open: **γ** (space curvature per unit mass) and **β** (non-linearity of g₀₀), each uniform over a wide box
(γ ∈ [−2,3], β ∈ [−3,4]). This box contains Einstein 1915 (1,1), Nordström 1913 (−1,½), Einstein 1911 (γ=0) and more.

## Run it
```
pip install -r requirements.txt
python3 run_regime2.py     # ~40 min on a laptop CPU, writes results.json, samples_*.npy, run_log.txt
python3 make_figure.py     # regime2_pre1915.png
cd MW_BOOK_REGIME2/src && python3 make_figs.py && python3 build_book.py \
  && python3 render.py $PWD/book.html $PWD/../MW_From_Data_to_Laws_Regime2.pdf   # needs playwright + Chrome
```

## Pipeline
- **A · Solver.** Exact geodesics in the (γ,β) metric, integrated numerically with 60-digit mpmath (`solver.py`).
  600 orbits and 600 light rays. No perihelion or deflection formula is used anywhere.
  Known-truth check: GR gives Mercury 42.98″/cy and solar-limb deflection 1.751″; Nordström gives −7.16″/cy.
- **Law read-out (equations come out, not in).** Least squares on a neutral library {1, γ, β, γ², β², γβ, e², 1/a}:
  - perihelion: Δφ·a(1−e²)/(2π·GM/c²) = **2.000 + 2.000γ − 1.000β**, i.e. Δφ = (2+2γ−β)/3 · 6πGM/(c²a(1−e²))
  - light: δ·r₀/(GM/c²) = **2.000 + 2.000γ**, i.e. δ = (1+γ)/2 · 4GM/(c²r₀); β drops out.
- **B · Manifold.** An MLP surrogate learned from the solver data; held-out max error 0.013 (≈0.4% of Mercury's GR value). PASS.
- **C · Known-truth gates.** Synthetic Newcomb-like data from known theories → posterior recovers the truth in all 3
  cases (GR, Nordström, an off-GR ridge point), and Nordström data excludes GR. PASS.
- **D · Posterior on real 1895 data** (Pyro NUTS, 4000 samples).
- **E · Residuals.** **F · Field-equation family.** **G · Prediction + held-out tests.**

## Results
**1. The sky of 1915 allows a family, not a point.** Posterior is a ridge, corr(γ,β) = 0.997:
`2γ − β = 0.89 [0.61, 1.17]` (95%), i.e. perihelion factor (2+2γ−β)/3 = 0.96 [0.87, 1.06].
GR (2γ−β = 1) is on the ridge. γ alone: [−0.95, 2.34]. The perihelion data cannot tell the members apart.

**2. Nordström 1913 is excluded.** It predicts −1/6 of GR (−7.2″/cy, backwards) against 41.2±2.1 observed.

**3. The family as field equations.** Scalar–tensor theories
`G_μν = 2∂_μφ∂_νφ − g_μν(∂φ)² + 8πG T*_μν`, with matter coupled to A²(φ)g, A = exp(α₀φ + ½β₀φ²),
give γ−1 = −2α₀²/(1+α₀²), β−1 = β₀α₀²/(2(1+α₀²)²). The ridge is **β₀ = −8(1+α₀²)**:
a one-parameter family of field equations that all reproduce the 1915 sky, with **Einstein's equations at α₀ = 0**.
Posterior ratio β₀ / [−8(1+α₀²)] = 0.94 [−0.11, 1.16]; 61% of the posterior lies in this family (γ < 1);
the rest (γ > 1) needs a field with the opposite sign of kinetic energy.
Pure-metric, second-order field equations do not give a family: by Lovelock's theorem in 4D they reduce to Einstein (+Λ).
So the family lives in the coupling sector. That is a real, sharp statement about where an alternative to GR can live.

**4. Residuals: Mars.** At the posterior: Mercury +0.06σ, Venus −0.42σ, Earth +0.30σ, **Mars +1.80σ**. Every member
of the family scales all four planets by the same factor, so no theory in the family can explain Mars. MW points at a
non-gravitational cause (Newcomb's planetary masses / perturbations), not new gravity. Later ephemerides removed it.

**5. Experiment validator: the posterior names the deciding experiment.** Light bending depends on γ only, which
runs across the ridge. Predicted solar-limb deflection from pre-1915 data: **1.42″ [0.05, 2.93]**. That is wide
because nothing before 1915 measured γ. The posterior says to measure light bending, not more planets.
(Read-out vs direct null-geodesic solver on 200 posterior samples: max difference 1.2×10⁻⁵″.)

**6. Held-out tests (never seen by the fit):**
| Added | γ (95%) | β (95%) | deflection (″) |
|---|---|---|---|
| pre-1915 only | [−0.95, 2.34] | [−2.79, 3.79] | 1.42 [0.05, 2.93] |
| + 1919 Sobral 1.98±0.12, Príncipe 1.61±0.30 | 1.21 [0.96, 1.45] | 1.53 [0.95, 2.09] | 1.93 [1.71, 2.15] |
| + 2003 Cassini γ−1 = (2.1±2.3)×10⁻⁵ | 1.0000 [1.0000, 1.0001] | 1.11 [0.84, 1.42] | 1.7512 |

The family collapses to one member: γ = 1 from light, then β = 1.11 [0.84, 1.42] from the 1895 ridge. Einstein's (1,1) is
the surviving theory. β here is set by Newcomb's 1895 Mercury number alone; the modern perihelion fixes it to ~10⁻⁴.

![result](regime2_pre1915.png)

## What this shows, and what it does not
- **Shows:** with real 1895 data and pre-1915 laws as priors, MW returns (i) the perihelion law as an output,
  (ii) a one-parameter family of Einstein-like field equations with GR inside it, (iii) a residual (Mars) that it
  correctly assigns outside gravity, and (iv) the experiment that discriminates, which held-out 1919 and Cassini
  data then settle on GR. That is the Regime-2 loop end to end: family → residual → experiment → collapse.
- **Not claimed:** that MW derived GR from Mercury alone. No method can: the 1915 data sees only 2γ−β. The
  hypothesis space (a metric with two open coefficients, plus the scalar–tensor map) is a modelling choice; GR is in it.
- **Fixes v1** ([MW_Geometric_Intelligence/REDISCOVER_GR](https://github.com/RahulModak74/MW_Geometric_Intelligence/tree/master/REDISCOVER_GR)): v1 fitted 2,500 synthetic orbits generated from the 6π formula itself. v2 fits
  only the four real Newcomb numbers, and the solver contains no perihelion formula.
- 1919 errors are used as quoted (±0.12, ±0.30); if they are probable errors, σ is ~1.5× larger. The Sobral
  astrographic plates (0.93″, discarded by Eddington) are not included.

Citation: R. Modak, R. Walawalkar, MW framework, Zenodo DOI 10.5281/zenodo.19304813.

Files: `solver.py` (geodesics), `data_pre1915.py` (data + sources), `run_regime2.py` (pipeline), `results.json`,
`run_log.txt`, `samples_{0,1,2}.npy` (posteriors), `make_figure.py`, `regime2_pre1915.png`.
