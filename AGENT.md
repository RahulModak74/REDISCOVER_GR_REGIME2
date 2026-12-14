# AGENT.md — REDISCOVER_GR_REGIME2

*For AI coding agents. Humans: see [README.md](README.md).*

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
