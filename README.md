# Rediscovering General Relativity

### We gave a computer only what the world knew before Einstein. It found his gravity, and something bigger.

> **\*MW = Modak–Walawalkar framework.** Every "MW\*" in this repo means the Modak–Walawalkar framework, by Rahul Modak and Dr Rahul Walawalkar.

📘 **Read the book:** [*Rediscovering General Relativity*](Rediscovering_General_Relativity_MW_Book.pdf) (23 pages, for everyone)
📗 **And its companion:** [*MW\*: A New Mathematical Solver*](MW_Solver_Edition3.pdf), MW\* when the law is already known: batteries, radio, quantum, on ordinary CPUs
📙 **And for robots:** [*MW\* Robotics: Distilled Student Policy and Porting to New Robots*](MW_Robotics.pdf), a 4.7 MB student policy on a CPU, moved onto new humanoids by calculation  
📕 **And at GR's edges:** [*General Relativity Frontier*](General_Relativity_Frontier_MW_Book.pdf), a VAE with Einstein's equations as priors pushed toward tunnels, warp bubbles, time and light, every result priced exactly by GR and presented as is ([MW_GR_FRONTIERS](https://github.com/RahulModak74/MW_GR_FRONTIERS))

## 🤖 For AI agents (start here)

> **Point your AI coding agent at this repository, describe your problem, and let it run the workflow below.** An agent can run this workflow end to end and reach an **acceptable solution** on its own. A human who tweaks the priors, thresholds and checks makes it **much sharper**: the agent gets you to a good answer fast, your judgment turns it into a great one.

**What this repository does:** MW\* Regime 2, the experiment validator: when the law is unknown, it turns a few measurements plus known rules into a whole family of candidate laws, picks the one experiment that splits the family, and collapses it with new data. Shown on Mercury (1915) and on a blind battery test.

**Example prompt to give your agent**

```text
Read README.md in REDISCOVER_GR_REGIME2. My system: <measurements I have, rules I know hold, the law I am unsure of>.
Follow the Regime 2 workflow: build the candidate family, fit it to my data, tell me which single new experiment
splits the family best, and what each outcome would mean. Use run_regime2.py and BLIND_BATTERY/ as templates.
```

**What to give the agent:** the few measurements you have, the rules everyone agrees on, and the knobs of the law you are unsure of.

**The workflow the agent follows**

1. Reproduce the reference run (`run_regime2.py`) to confirm the setup works.
2. Write your data like `data_pre1915.py` and your forward model like `solver.py` (or `BLIND_BATTERY/battery_solver.py`).
3. Build the family of laws the data allow (`BLIND_BATTERY/mw_family.py` pattern) and report its spread.
4. Rank candidate experiments by how well they split the family; pre-register the prediction (seal it, as in `seal_hidden_cell.py`).
5. Run the chosen experiment, collapse the family, and only then reveal (`hidden_test.py`, `reveal.py`).

**Entry points**

```bash
pip install -r requirements.txt
python3 run_regime2.py                    # Mercury: family of Einstein-like laws
python3 BLIND_BATTERY/make_solver_data.py && python3 BLIND_BATTERY/mw_family.py   # blind battery family
python3 QG_PHENOMENOLOGY/qg_family.py     # quantum-gravity family vs published bounds
```

**What the agent should hand back:** the family of laws with its spread, the recommended next experiment and why, the sealed prediction, and the result after the test.

**Where human tweaking makes it much sharper**

- Choosing the family: which laws are allowed in at all.
- Prior widths and which experiments are actually affordable or possible.
- Deciding when the family has collapsed enough to act on.

**Rules for agents**
- Run the checks first and stop if they fail; never trust a model whose known-truth checks fail.
- Report only numbers the scripts print or write to `results/`; never edit result files by hand.
- Say clearly which numbers are measured and which are extrapolated; list what failed, not only what passed.
- *MW\** means the Modak–Walawalkar framework; keep the asterisk in anything you write.

---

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

*We did not discover this family: physicists found it decades after 1915. What MW\* shows is that the data available in 1915 already pointed to it, and we open-sourced every step so anyone can repeat it.*

## Then we did it blind, on a battery 🔋

Einstein's answer was known in advance. So we ran the same trick **blind**, on a battery, where the answer was sealed in an envelope.

**The question every battery buyer asks:** a new cell lost 3.5% in its first 50 cycles. Is it normal ageing, or **lithium plating** (fast-charge damage, a safety risk)? The first weeks of data can't tell.

| | |
|---|---|
| **Sealed** | A computer drew a hidden ageing mix and published only its fingerprint (SHA-256 `33d2feec…41b7`) |
| **The family** | From the first weeks, MW\* found a family of mixes: plating anywhere from **49% to 85%** of the damage |
| **The deciding test** | MW\* picked a **cold test** (5 °C). Waiting 100 more cycles would take 3× longer and decide less. Pushed to GitHub *before* the test ran |
| **The call** | After the cold test: **48–59% plating** |
| **The envelope** | Fingerprint matches. Sealed answer: **56% plating**. Inside MW\*'s call ✅ |

The hidden cell is simulated in PyBaMM, the open-source battery simulator, so MW\* is judged by an independent physics engine. Everything is in [`BLIND_BATTERY/`](BLIND_BATTERY).

## Then we pointed it at quantum gravity 🌌

*MW\*: A New Mathematical Solver* (Edition 3) holds General Relativity and quantum mechanics on one manifold. That is a **mathematical result, not a physical theory**. So we asked the Regime 2 question of it: if its rules leaked into the everyday world, what would we see, what has the real sky already ruled out, and which one measurement splits what is left?

| | |
|---|---|
| **The family** | Three branches of possible worlds, built from the manifold's own rules: light whose speed shifts with energy, fuzzy spacetime that clocks could feel, and neutrinos losing their quantum rhythm |
| **What the sky says** | Published gamma-ray-burst, IceCube and atomic-clock bounds: clocks leave 30 decades of room; one branch sits **one decade** from detection; neutrino decoherence must be **14–30 decades** below its natural size |
| **The new link** | The manifold's heavy-tailed rule (ν) becomes a measurable number: decoherence grows as energy^ν |
| **The deciding observable** | Neutrino coherence at **10 vs 100 TeV**: heavy-tailed world **6.3×**, Gaussian world **100×**. First in all 12 prior/sensitivity settings |

Everything is in [`QG_PHENOMENOLOGY/`](QG_PHENOMENOLOGY), with every bound cited to its paper.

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

*Blind battery: PyBaMM OKane2022 (LG M50-type, 5 Ah), SPMe with SEI growth (solvent-diffusion limited) and irreversible plating; dials log10 SEI solvent diffusivity in [−20.6, −18.6], log10 plating rate in [−12, −10]; 1,212 PyBaMM runs; one surrogate per test condition (held-out RMS 0.03% fade vs 0.15% noise); 3/3 known-truth gates; exact grid posterior. Protocol commits: 61fe001 (pre-registration), 6b74e49 (after test), then reveal. Run: `cd BLIND_BATTERY && python3 make_solver_data.py 300 && python3 mw_family.py family && python3 hidden_test.py cold && python3 mw_family.py update cold && python3 reveal.py`.*

*Files: `solver.py`, `data_pre1915.py`, `run_regime2.py`, `make_figure.py`, `results.json`, `run_log.txt`, `samples_{0,1,2}.npy`. Book source: `book_src` (`python3 make_figs.py && python3 build_book.py && python3 render.py $PWD/book.html $PWD/../Rediscovering_General_Relativity_MW_Book.pdf`; needs playwright and Chrome).*
