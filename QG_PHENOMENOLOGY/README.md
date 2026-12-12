# From the quantum-gravity manifold to the next experiment

> **\*MW = Modak–Walawalkar framework.**

### The bridge from Regime 1 to Regime 2

*MW\*: A New Mathematical Solver* (Edition 3, chapters 11–12) built one manifold that holds General Relativity and quantum mechanics together. That is a **mathematical result, not a physical theory**, and it stays one here.

This folder asks the Regime 2 question of it: **if the manifold's rules leaked into the everyday world, what would we see, which of those possibilities does the real sky already rule out, and which single measurement would split what is left?**

We did this with Mercury in 1915 (family → the eclipse) and with a battery, blind (family → the cold test). This is the same loop, pointed at quantum gravity.

![The family map and the deciding observable](qg_family.png)

## The manifold's rules, read at low energy

The manifold carries two rules that could show up in experiments:

| Rule in the manifold (Edition 3) | What it would look like at low energy | Who measures it |
|---|---|---|
| **C3** · space and time cannot both be pinned below the Planck area (Δx·Δt ≥ ℓ_P²) | light of different colours travelling at slightly different speeds; a "fuzzy" spacetime that atomic clocks can feel | gamma-ray bursts, atomic clocks |
| **C6** · rare, heavy-tailed "discreteness events" (Student-t, ν = 0.8) | neutrinos slowly losing their quantum rhythm as they fly | neutrino oscillations |

Each rule can be realised in several ways, and each way has a strength dial. Together they make a **family of possible worlds**: three branches (canonical non-commutativity, a universal κ-type speed shift, a polarization-splitting speed shift), each with dials for linear and quadratic speed shifts, clock-visible fuzziness, and neutrino decoherence with its own energy law.

## What the real world already says

We put in **only published bounds** ([`bounds.py`](bounds.py) lists every number with its paper): LHAASO's record gamma-ray burst GRB 221009A, GRB polarization, IceCube's 10.7-year neutrino-decoherence search, and the atomic-clock limits on non-commutativity.

| | |
|---|---|
| **Clocks: 30 decades of room** | Canonical non-commutativity at the Planck scale sits 30 decades below what clocks can see. Clocks say nothing about the family yet. |
| **Slow light at high energy: 14 decades of room** | The quadratic speed shift is free for the foreseeable future. |
| **Universal linear speed shift: 1 decade too strong** | LHAASO already pushes this branch 10× below its natural Planck-scale strength. It is alive, and **right at the edge**. |
| **Polarization-splitting branch: 13 decades too strong** | GRB polarization almost empties this branch. |
| **Neutrino decoherence: the sharpest cut** | Every member must turn its decoherence down by **14 decades** (Gaussian discreteness) or **30 decades** (heavy-tailed ν = 0.8, the book's choice). |

**The new link.** A heavy-tailed discreteness prior does not give the usual "decoherence grows with energy squared". It gives decoherence that grows as **energy to the power ν**. So the ν in the manifold's prior C6 becomes a number a neutrino telescope can measure.

## Which experiment splits the family?

We asked how much each candidate observation, made 10× more sensitive than today, would shrink the family (expected information gain). We repeated this under four different prior beliefs and three sensitivity gains: 12 settings in all.

| Observation | Information (bits, typical) | Range over 4 priors |
|---|---|---|
| **Neutrino coherence at two energies, 10 and 100 TeV** | **1.40** | 0.33 – 2.58 |
| Neutrino coherence, one energy band | 0.73 | 0.17 – 1.51 |
| GRB photon timing, linear term | 0.20 | 0.04 – 0.24 |
| GRB polarization | 0.09 | 0.01 – 0.09 |
| GRB photon timing, quadratic term | 0.00 | 0.00 |
| Atomic clocks | 0.00 | 0.00 |

Neutrino coherence comes first in all 12 settings. GRB timing and polarization share second place.

### The deciding observable

> **How much faster TeV neutrinos lose their quantum rhythm at 100 TeV than at 10 TeV.**
> A heavy-tailed world (ν = 0.8) predicts **6.3×**. A Gaussian world predicts **100×**.

This is the quantum-gravity version of the 1919 eclipse: one number, read at two energies, splits the family. Its home is a large neutrino telescope with a lever arm in energy (IceCube-Gen2, KM3NeT).

**For the question "which branch is the world on?"**, the answer is **GRB photon timing at higher energy** (CTAO, LHAASO). A universal linear speed shift is already within one decade of detection, and the canonical branch predicts none at all.

## What this is, and what it is not

It is a map: the manifold's rules, a stated dictionary to low-energy effects, every published bound applied, and a ranked next experiment. It is not a theory of quantum gravity and makes no claim about how spacetime works. The phenomena themselves (modified dispersion, non-commutativity, decoherence) are an established field. What is new here is the family map from one manifold and the ranking of experiments across it.

*For developers.* `python3 qg_family.py` runs in about 4 minutes on a laptop CPU and writes `results.json`. Then `python3 make_figure.py` draws the figure. Three known-truth gates run first, and the script stops if any fails:

- **G1** checks the ν → decoherence-power law. Coherence after N Planck cells, computed from the exact Student-t characteristic function, matches exp(−N·C_ν·a^ν) to within 0.1% for ν = 0.5, 0.8, 1, 1.5. Real Student-t draws give 1.013 against a predicted 1.000.
- **G2** checks the information-gain estimator on a Gaussian case with a known answer: 3.33 bits at k = 10.
- **G3** checks bound encoding: a member placed on the LHAASO limit sits at z = 1.645.

Dictionary:
- n_D = ν for ν < 2 and 2 otherwise, with Γ(E) = ζ·M_Pl·(E/M_Pl)^n_D. ζ = 1 is IceCube's "natural Planck-suppressed" rate.
- Limits for non-integer n are interpolated log-linearly between IceCube's integer-n limits at E₀ = 1 TeV.
- Bounds enter as one-sided Gaussians (width = limit/z).
- The priors are four: log₁₀ coefficients ~ N(0, s) for s = 5, 10, 20 decades, or flat over [−60, 5].
- ν ~ U(0.3, 4).
- Information is computed with the prior-contrastive estimator (Foster et al. 2020), a lower bound.
- k is a common, assumed sensitivity gain. No instrument forecast is cited.
- The two-energy neutrino row is an assumed design: today's n = 0 damping sensitivity at both 10 and 100 TeV.
- The κ-type and polarization branches are treated as clock-silent.
- At s = 5 only 492 effective samples remain. Its rankings agree with the other priors.

The curvature term β·R·ℓ_P² from the Edition 3 appendix is at most 10⁻⁷⁸ even inside a neutron star, so it is reported and not mapped. The trained decoder weights are not used: the family comes from the manifold's priors, which are what carry over to low energy.
