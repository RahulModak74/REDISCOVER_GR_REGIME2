# Rediscovering General Relativity

### We gave a computer only what the world knew before Einstein. It found his gravity, and something bigger.

> **\*MW = Modak–Walawalkar framework.** Every "MW\*" in this repo means the Modak–Walawalkar framework, by Rahul Modak and Dr Rahul Walawalkar.

📘 **Read the book:** [*Rediscovering General Relativity*](Rediscovering_General_Relativity_MW_Book.pdf) (17 pages, for everyone)
📗 **And its companion:** [*MW\*: A New Mathematical Solver*](MW_Solver_Edition3.pdf), MW\* when the law is already known: batteries, radio, quantum, on ordinary CPUs
📙 **And for robots:** [*MW\* Robotics: Distilled Student Policy and Porting to New Robots*](MW_Robotics.pdf), a 4.7 MB student policy on a CPU, moved onto new humanoids by calculation

![From a family of universes to one survivor](book_src/fig/family_to_one.png)

---

## The mystery

In 1859, astronomers noticed that Mercury's orbit swings around the Sun **43 arcseconds per century** faster than Newton's gravity allows. They hunted for a hidden planet, *Vulcan*, for decades. It was never there. In November 1915 Albert Einstein solved it with General Relativity.

**We asked: could the 1915 sky itself have pointed the way to his theory?**

## The challenge

We gave MW\* only:

- **4 numbers** measured in 1895: how much Mercury, Venus, Earth and Mars swing extra
- **3 rules** everyone already knew before 1915
- **no General Relativity at all**

Then we asked: *which laws of gravity does the sky allow?*

## What MW\* found

| | |
|---|---|
| **6π** | Einstein's famous Mercury formula, pulled out of computed orbits. It was never typed in. |
| **1 family** | Not one answer: a whole **family of Einstein-like universes** that all explain the 1915 sky. Einstein's is one of them. |
| **1 experiment** | MW\* pointed at the one test that splits the family: **starlight bending around the Sun**. More planets would never decide it. |
| **1 survivor** | Add the 1919 eclipse and the 2003 Cassini space probe, and the family collapses. One universe is left: **Einstein's**. |

> **Mercury alone could never have picked Einstein. It picked a family with Einstein inside it, and pointed at the eclipse that would leave only him.**

*We did not discover this family: physicists found it decades after 1915. What MW\* did is rediscover how it would have been discovered from the data available in 1915, and we open-sourced the entire path so anyone can repeat it.*

## Why the family is the real discovery

Most computer methods hand you **one** equation and sound sure about it. Give them the 1915 sky and they would pick one point in the family, maybe Einstein's, maybe not, with no warning that others fit just as well.

MW\* hands you the **whole family**. That gives you four things:

- **What the data has settled**, and what it hasn't
- **Which experiment to run next**, and which ones would waste money
- **Real discoveries versus data problems.** Mercury's oddity was new gravity. Mars's small oddity was a data issue, and MW\* could tell them apart.
- **One law at the end**, as new data shrinks the family

The same move works wherever the law is only partly known and experiments are expensive: new battery chemistries, failures in the field, new materials.

## Run it yourself

A laptop, open code, about 40 minutes. No GPU, no supercomputer.

```
git clone https://github.com/RahulModak74/REDISCOVER_GR_REGIME2
cd REDISCOVER_GR_REGIME2
pip install -r requirements.txt
python3 run_regime2.py
```

## The MW\* family of repos

[MW_Geometric_Intelligence](https://github.com/RahulModak74/MW_Geometric_Intelligence) (the framework) ·
[QUANTUM_GRAVITY_WITH_MW](https://github.com/RahulModak74/QUANTUM_GRAVITY_WITH_MW) ·
[Quantum_Compute_MW](https://github.com/RahulModak74/Quantum_Compute_MW) ·
[MW_Robotics](https://github.com/RahulModak74/MW_Robotics)

*Rahul Modak and Dr Rahul Walawalkar · Bayesian Cybersecurity Pvt Ltd · Zenodo DOI [10.5281/zenodo.19304813](https://doi.org/10.5281/zenodo.19304813)*

---

## For developers

*The data: Newcomb (1895) anomalous perihelion motions e·dπ/dt, in arcseconds per century, as printed by Einstein (18 Nov 1915): Mercury 8.48 ± 0.43, Venus −0.05 ± 0.25, Earth 0.10 ± 0.13, Mars 0.75 ± 0.35. Nothing else is fitted. Held out: 1919 eclipse (Sobral 1.98 ± 0.12″, Príncipe 1.61 ± 0.30″) and Cassini 2003 (γ − 1 = (2.1 ± 2.3) × 10⁻⁵).*

*The priors: Eötvös (universal free fall → metric gravity), special relativity (flat far away), Newton (first order). This leaves the metric ds² = −(1 − 2U + 2βU²)c²dt² + (1 + 2γU)(dr² + r²dΩ²) with two open dials, γ ∈ [−2, 3] and β ∈ [−3, 4], uniform.*

*The pipeline (`run_regime2.py`): (A) exact geodesics for 600 orbits and 600 light rays (`solver.py`, 60-digit mpmath, no perihelion formula anywhere); a least-squares read-out returns perihelion ∝ 2 + 2γ − β and light bending ∝ 2 + 2γ. (B) A small neural surrogate learned from solver runs (held-out error ≈ 0.4% of Mercury). (C) Known-truth tests on synthetic data from GR, Nordström and an off-GR point, all recovered. (D) Pyro NUTS posterior on the real data. (E) Residuals. (F) Mapping to field equations. (G) Predictions, then the held-out updates.*

*Key numbers (all in `results.json` and `run_log.txt`): ridge 2γ − β = 0.89 [0.61, 1.17], corr(γ, β) = 0.997; Nordström (perihelion −1/6 of GR) excluded; the family of field equations is scalar–tensor gravity with β₀ = −8(1 + α₀²), with GR at α₀ = 0 (Lovelock: metric-only second-order theories in 4D are GR + Λ); Mars residual +1.8σ; predicted light bending 1.42″ [0.05, 2.93]; after 1919 γ = 1.21 [0.96, 1.45]; after Cassini γ = 1.0000, β = 1.11 [0.84, 1.42].*

*An earlier attempt (MW_Geometric_Intelligence/REDISCOVER_GR) fitted synthetic orbits made from the 6π formula. This repo uses only the real 1895 numbers.*

*Files: `solver.py`, `data_pre1915.py`, `run_regime2.py`, `make_figure.py`, `results.json`, `run_log.txt`, `samples_{0,1,2}.npy`. Book source: `book_src` (`python3 make_figs.py && python3 build_book.py && python3 render.py $PWD/book.html $PWD/../Rediscovering_General_Relativity_MW_Book.pdf`; needs playwright and Chrome).*
